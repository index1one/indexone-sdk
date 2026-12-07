"""Python SDK for the Index One REST API.

`indexone.generated` is the client generated from https://indexone.io/openapi.json: one module per endpoint,
under `indexone.generated.api.<tag>`, and typed models in `indexone.generated.models`. `Client` works with
every generated function and adds the helpers for the common jobs: `run_backtest`, `execute` and `deploy`.
"""

import json
import os
import time
from collections.abc import Callable
from typing import Any

import httpx2

from .generated.api.backtests import get_backtest
from .generated.api.execution_engine import execute_operations, simulate_workflow
from .generated.api.workflows import create_workflow, get_workflow
from .generated.client import AuthenticatedClient
from .generated.models import CreateWorkflowBody, ExecuteOperationsBody, SimulateWorkflowBody

__version__ = "0.1.0"
__all__ = ["BASE_URL", "Client", "IndexOneError"]

BASE_URL = "https://api.indexone.io"


class IndexOneError(Exception):
    """An error answer from the API (`status` is its HTTP status), or a run that failed (`status` is None).
    `body` is the decoded answer."""

    def __init__(self, message: str, *, status: int | None = None, body: Any = None):
        super().__init__(message)
        self.status, self.body = status, body


class Client(AuthenticatedClient):
    """A client for the Index One API.

    `api_key` is your team's key, sent as `x-api-key`; it defaults to $INDEXONE_API_KEY, and it acts as your
    team on every workflow, dataset, delivery and /query endpoint. `id_token` is optional: a signed-in user's
    Cognito id token (from the generated `sign_in`), sent raw as `Authorization`, to act as that user instead.
    Only the account endpoints (/self, /teams/{id} with its billing, invites and keys) require it. Other
    keyword arguments go to the generated client.
    """

    def __init__(self, api_key: str | None = None, *, id_token: str | None = None, base_url: str = BASE_URL,
                 **kwargs: Any):
        token = api_key or kwargs.pop("token", None) or os.environ.get("INDEXONE_API_KEY")
        if not token:
            raise ValueError("No API key: pass api_key= or set INDEXONE_API_KEY.")
        if id_token:
            kwargs["headers"] = {**kwargs.get("headers", {}), "Authorization": id_token}
        # The gateway answers within 29 s and GET /backtests waits server-side for a run to land;
        # httpx2's 5 s default would cut both short.
        kwargs.setdefault("timeout", httpx2.Timeout(30.0))
        kwargs.setdefault("prefix", "")
        kwargs.setdefault("auth_header_name", "x-api-key")
        super().__init__(base_url=base_url, token=token, **kwargs)

    def run_backtest(self, index_parameters: dict[str, Any], *, timeout: float = 1800, poll_interval: float = 3
                     ) -> dict[str, Any]:
        """Backtest a workflow (POST /simulate) and wait for it to finish. Returns the result: `name`,
        `start`/`end` value, `cumulative_return`, `errors` and the value series under `values`. Nothing live
        is created; each call counts as one backtest against your plan."""
        launched = _json(simulate_workflow.sync_detailed(
            client=self, body=SimulateWorkflowBody.from_dict({"index_parameters": index_parameters})))
        backtest_id = launched["backtest_id"]

        def read():
            # 2000 is the most series points it serves.
            result = _json(get_backtest.sync_detailed(backtest_id, client=self, include_series=True, max_points=2000))
            if result["status"] == "failed":
                raise IndexOneError(result.get("error") or f"backtest {backtest_id} failed", body=result)
            return result if result["status"] == "completed" else None

        return _until(read, timeout, poll_interval, backtest_id)

    def execute(self, operations: list[dict[str, Any]]) -> dict[str, Any]:
        """Run operations once (POST /execute) and return each one's output, keyed by operation id. Nothing
        is persisted unless an operation persists. Table outputs arrive column-wise, `{column: [values]}`,
        with numbers rounded to 2 dp; the index read operations take `format: "dict"` for full-precision
        rows. Raises IndexOneError naming each operation that failed."""
        body = _json(execute_operations.sync_detailed(
            client=self, body=ExecuteOperationsBody.from_dict({"operations": operations})))
        failed = {op_id: r.get("message") for op_id, r in body.items() if (r.get("state") or {}).get("error")}
        if failed:
            raise IndexOneError(f"operations failed: {failed}", body=body)
        return {op_id: r.get("output") for op_id, r in body.items()}

    def deploy(self, index_parameters: dict[str, Any], *, timeout: float = 1800, poll_interval: float = 10
               ) -> dict[str, Any]:
        """Create a LIVE index from a workflow (POST /workflows) and wait until it is live. The API backtests
        it over its history, persists that history and schedules it to calculate every session. Takes one
        of your team's live-index slots. Returns the index's workflow record."""
        created = _json(create_workflow.sync_detailed(
            client=self, body=CreateWorkflowBody.from_dict({"index_parameters": index_parameters})))

        def read():
            record = _json(get_workflow.sync_detailed(created["id"], client=self))
            if record.get("stage") == "failed":
                raise IndexOneError(record.get("failure_reason") or f"deploy of {created['id']} failed", body=record)
            return None if record.get("stage") == "pending" else record

        return _until(read, timeout, poll_interval, created["id"])


def _json(response) -> Any:
    """The decoded body of a generated or httpx2 response; IndexOneError for a 4xx/5xx."""
    try:
        body = json.loads(response.content) if response.content else None
    except ValueError:
        body = response.content.decode(errors="replace")
    if response.status_code >= 400:
        detail = body.get("error") if isinstance(body, dict) else body
        raise IndexOneError(f"{int(response.status_code)}: {detail}", status=int(response.status_code), body=body)
    return body


def _until(read: Callable[[], Any], timeout: float, poll_interval: float, label: str) -> Any:
    deadline = time.monotonic() + timeout
    while (result := read()) is None:
        if time.monotonic() >= deadline:
            raise TimeoutError(f"{label} still running after {timeout:g} s; poll it again later.")
        time.sleep(poll_interval)
    return result
