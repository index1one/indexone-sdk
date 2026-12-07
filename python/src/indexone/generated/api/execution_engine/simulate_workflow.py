from http import HTTPStatus
from typing import Any

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.simulate_workflow_body import SimulateWorkflowBody
from ...models.simulate_workflow_response_200 import SimulateWorkflowResponse200
from ...types import Response


def _get_kwargs(
    *,
    body: SimulateWorkflowBody,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/simulate",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Error | SimulateWorkflowResponse200 | None:
    if response.status_code == 200:
        response_200 = SimulateWorkflowResponse200.from_dict(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = Error.from_dict(response.json())

        return response_400

    if response.status_code == 401:
        response_401 = Error.from_dict(response.json())

        return response_401

    if response.status_code == 402:
        response_402 = Error.from_dict(response.json())

        return response_402

    if response.status_code == 403:
        response_403 = Error.from_dict(response.json())

        return response_403

    if response.status_code == 422:
        response_422 = Error.from_dict(response.json())

        return response_422

    if response.status_code == 500:
        response_500 = Error.from_dict(response.json())

        return response_500

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[Error | SimulateWorkflowResponse200]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    body: SimulateWorkflowBody,
) -> Response[Error | SimulateWorkflowResponse200]:
    """Backtest a workflow definition

     Launches a historical simulation of an index definition and returns a pollable backtest id
    immediately — the same launch-now/fetch-later shape as the MCP `run_backtest` tool. The run replays
    the DAG over every scheduled date from `start_time` to now; its value series, holdings and
    statistics are persisted to a backtest blob. Nothing live is created and no schedule is registered.

    The body is `{"index_parameters": {...}}` — the same object `POST /workflows` would take.

    Fetch the result from `GET /backtests/{backtest_id}`, which waits server-side for the in-flight
    window so polling straight after this call is fine. Optionally pass `websocket_id` (or
    `connection_id`) to *also* stream progress frames over the WebSocket API as the run computes.

    Because the id comes back at once, the 29-second API Gateway integration timeout can never sever the
    launch. This route runs a backtest only — `stage` is forced to `backtest`; creating a live index is
    `POST /workflows`. Requires a team API key.

    Args:
        body (SimulateWorkflowBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | SimulateWorkflowResponse200]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient,
    body: SimulateWorkflowBody,
) -> Error | SimulateWorkflowResponse200 | None:
    """Backtest a workflow definition

     Launches a historical simulation of an index definition and returns a pollable backtest id
    immediately — the same launch-now/fetch-later shape as the MCP `run_backtest` tool. The run replays
    the DAG over every scheduled date from `start_time` to now; its value series, holdings and
    statistics are persisted to a backtest blob. Nothing live is created and no schedule is registered.

    The body is `{"index_parameters": {...}}` — the same object `POST /workflows` would take.

    Fetch the result from `GET /backtests/{backtest_id}`, which waits server-side for the in-flight
    window so polling straight after this call is fine. Optionally pass `websocket_id` (or
    `connection_id`) to *also* stream progress frames over the WebSocket API as the run computes.

    Because the id comes back at once, the 29-second API Gateway integration timeout can never sever the
    launch. This route runs a backtest only — `stage` is forced to `backtest`; creating a live index is
    `POST /workflows`. Requires a team API key.

    Args:
        body (SimulateWorkflowBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | SimulateWorkflowResponse200
    """

    return sync_detailed(
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    body: SimulateWorkflowBody,
) -> Response[Error | SimulateWorkflowResponse200]:
    """Backtest a workflow definition

     Launches a historical simulation of an index definition and returns a pollable backtest id
    immediately — the same launch-now/fetch-later shape as the MCP `run_backtest` tool. The run replays
    the DAG over every scheduled date from `start_time` to now; its value series, holdings and
    statistics are persisted to a backtest blob. Nothing live is created and no schedule is registered.

    The body is `{"index_parameters": {...}}` — the same object `POST /workflows` would take.

    Fetch the result from `GET /backtests/{backtest_id}`, which waits server-side for the in-flight
    window so polling straight after this call is fine. Optionally pass `websocket_id` (or
    `connection_id`) to *also* stream progress frames over the WebSocket API as the run computes.

    Because the id comes back at once, the 29-second API Gateway integration timeout can never sever the
    launch. This route runs a backtest only — `stage` is forced to `backtest`; creating a live index is
    `POST /workflows`. Requires a team API key.

    Args:
        body (SimulateWorkflowBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | SimulateWorkflowResponse200]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
    body: SimulateWorkflowBody,
) -> Error | SimulateWorkflowResponse200 | None:
    """Backtest a workflow definition

     Launches a historical simulation of an index definition and returns a pollable backtest id
    immediately — the same launch-now/fetch-later shape as the MCP `run_backtest` tool. The run replays
    the DAG over every scheduled date from `start_time` to now; its value series, holdings and
    statistics are persisted to a backtest blob. Nothing live is created and no schedule is registered.

    The body is `{"index_parameters": {...}}` — the same object `POST /workflows` would take.

    Fetch the result from `GET /backtests/{backtest_id}`, which waits server-side for the in-flight
    window so polling straight after this call is fine. Optionally pass `websocket_id` (or
    `connection_id`) to *also* stream progress frames over the WebSocket API as the run computes.

    Because the id comes back at once, the 29-second API Gateway integration timeout can never sever the
    launch. This route runs a backtest only — `stage` is forced to `backtest`; creating a live index is
    `POST /workflows`. Requires a team API key.

    Args:
        body (SimulateWorkflowBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | SimulateWorkflowResponse200
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
        )
    ).parsed
