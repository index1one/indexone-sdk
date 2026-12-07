import enum
import importlib
import inspect
import json
import pkgutil
import re
import typing
from pathlib import Path
from types import SimpleNamespace

import httpx2
import pytest

import indexone
import indexone.generated.api
from indexone.generated.api.workflows import list_workflows

SPEC = json.loads((Path(__file__).parents[2] / "openapi.json").read_text(encoding="utf-8"))
OPERATIONS = [(method, path, op) for path, item in SPEC["paths"].items() for method, op in item.items()
              if method in {"get", "put", "post", "delete", "patch"}]


def endpoint_module(op):
    """The generator's module for an operation: its first tag, then its operationId in snake case."""
    tag, name = op["tags"][0].lower().replace(" ", "_"), re.sub("(?<!^)(?=[A-Z])", "_", op["operationId"]).lower()
    return importlib.import_module(f"indexone.generated.api.{tag}.{name}")


def client(handler, **kwargs):
    return indexone.Client("key", httpx_args={"transport": httpx2.MockTransport(handler)}, **kwargs)


def routes(answers, sent):
    """A transport handler answering each "METHOD /path" from a list of bodies, recording each request."""
    def handle(request):
        sent.append(request)
        body = answers[f"{request.method} {request.url.path}"].pop(0)
        return httpx2.Response(body.pop("_status", 200), json=body)
    return handle


def test_every_spec_operation_has_one_generated_function():
    modules = {m.name for m in pkgutil.walk_packages(indexone.generated.api.__path__, "indexone.generated.api.")
               if not m.ispkg}
    assert modules == {endpoint_module(op).__name__ for _, _, op in OPERATIONS}


@pytest.mark.parametrize("method,path,op", OPERATIONS, ids=[op["operationId"] for _, _, op in OPERATIONS])
def test_every_operation_builds_the_request_the_spec_describes(method, path, op):
    build = endpoint_module(op)._get_kwargs
    hints = typing.get_type_hints(build)

    def dummy(hint):
        if issubclass(hint, enum.Enum):
            return next(iter(hint))
        return "X" if hint is str else SimpleNamespace(to_dict=dict)  # else a body model

    required = [n for n, p in inspect.signature(build).parameters.items() if p.default is p.empty]
    kwargs = build(**{name: dummy(hints[name]) for name in required})
    assert (kwargs["method"], kwargs["url"]) == (method, re.sub(r"\{[^}]+\}", "X", path))


def test_client_reads_the_key_from_the_environment(monkeypatch):
    monkeypatch.setenv("INDEXONE_API_KEY", "env-key")
    assert indexone.Client().token == "env-key"
    assert indexone.Client("explicit").token == "explicit"
    monkeypatch.delenv("INDEXONE_API_KEY")
    with pytest.raises(ValueError):
        indexone.Client()


def test_client_sends_the_key_and_a_raw_id_token():
    sent = []
    c = client(routes({"GET /workflows": [{"_status": 200}]}, sent), id_token="eyJ.token")
    assert list_workflows.sync_detailed(client=c, fields="id,name").status_code == 200
    request = sent[0]
    assert str(request.url) == f"{indexone.BASE_URL}/workflows?fields=id%2Cname"
    assert request.headers["x-api-key"] == "key"
    assert request.headers["authorization"] == "eyJ.token"  # raw: the API rejects a "Bearer " prefix


def test_with_headers_keeps_the_client_and_its_key():
    c = indexone.Client("key", base_url="https://example.test").with_headers({"Authorization": "tok"})
    assert isinstance(c, indexone.Client)
    http = c.get_httpx_client()
    assert (str(http.base_url), http.headers["x-api-key"], http.headers["authorization"]) == (
        "https://example.test", "key", "tok")


def test_run_backtest_launches_then_polls_until_completed():
    sent = []
    c = client(routes({
        "POST /simulate": [{"ok": True, "backtest_id": "bkt_1", "status": "running"}],
        "GET /backtests/bkt_1": [{"status": "running"}, {"status": "running"},
                                 {"status": "completed", "cumulative_return": 0.25}],
    }, sent))
    params = {"name": "P", "operations": [{"id": "t", "operation": "trigger", "input": [{"$ref": "x"}]}]}
    assert c.run_backtest(params, poll_interval=0)["cumulative_return"] == 0.25
    assert json.loads(sent[0].content) == {"index_parameters": params}
    assert len(sent) == 4 and sent[-1].url.params["include_series"] == "true"


def test_run_backtest_raises_on_a_failed_run_and_on_timeout():
    def answers(status):
        return {"POST /simulate": [{"ok": True, "backtest_id": "bkt_1", "status": "running"}],
                "GET /backtests/bkt_1": [{"status": status, "error": "empty index"}]}

    with pytest.raises(indexone.IndexOneError, match="empty index"):
        client(routes(answers("failed"), [])).run_backtest({}, poll_interval=0)
    with pytest.raises(TimeoutError, match="bkt_1"):
        client(routes(answers("running"), [])).run_backtest({}, timeout=0, poll_interval=0)


def test_api_errors_carry_status_and_body():
    c = client(routes({"POST /simulate": [{"_status": 401, "error": "Missing or invalid API key.",
                                           "code": "invalid_api_key"}]}, []))
    with pytest.raises(indexone.IndexOneError) as raised:
        c.run_backtest({})
    assert raised.value.status == 401 and raised.value.body["code"] == "invalid_api_key"


def test_execute_returns_outputs_by_operation_id():
    ok = {"state": {"error": False}, "output": [{"time": "2026-12-01 21:00:00", "value": 1012.5}], "message": None}
    sent = []
    c = client(routes({"POST /execute": [{"values": ok}]}, sent))
    ops = [{"id": "values", "operation": "get_index_values", "parameters": {"id": "idx_1", "format": "dict"}}]
    assert c.execute(ops) == {"values": ok["output"]}
    assert json.loads(sent[0].content) == {"operations": ops}

    bad = {"state": {"error": True}, "output": None, "message": "no such index"}
    with pytest.raises(indexone.IndexOneError, match="no such index"):
        client(routes({"POST /execute": [{"values": ok, "holdings": bad}]}, [])).execute(ops)


def test_deploy_posts_index_parameters_and_waits_for_live():
    sent = []
    c = client(routes({
        "POST /workflows": [{"id": "idx_1", "backtest_id": "bkt_1", "stage": "pending"}],
        "GET /workflows/idx_1": [{"id": "idx_1", "stage": "pending"}, {"id": "idx_1", "stage": "live"}],
    }, sent), id_token="tok")
    assert c.deploy({"name": "P", "operations": []}, poll_interval=0)["stage"] == "live"
    assert json.loads(sent[0].content) == {"index_parameters": {"name": "P", "operations": []}}

    failing = routes({"POST /workflows": [{"id": "idx_2"}],
                      "GET /workflows/idx_2": [{"stage": "failed", "failure_reason": "no holdings"}]}, [])
    with pytest.raises(indexone.IndexOneError, match="no holdings"):
        client(failing).deploy({}, poll_interval=0)
