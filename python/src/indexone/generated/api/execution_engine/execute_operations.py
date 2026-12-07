from http import HTTPStatus
from typing import Any

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.execute_operations_body import ExecuteOperationsBody
from ...models.execute_operations_response_200 import ExecuteOperationsResponse200
from ...types import Response


def _get_kwargs(
    *,
    body: ExecuteOperationsBody,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/execute",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Error | ExecuteOperationsResponse200 | None:
    if response.status_code == 200:
        response_200 = ExecuteOperationsResponse200.from_dict(response.json())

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

    if response.status_code == 404:
        response_404 = Error.from_dict(response.json())

        return response_404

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
) -> Response[Error | ExecuteOperationsResponse200]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    body: ExecuteOperationsBody,
) -> Response[Error | ExecuteOperationsResponse200]:
    """Execute an operation DAG

     Runs an operation graph once and returns each operation's outcome, keyed by operation id. Nothing is
    persisted unless an operation in the graph persists. The workflow builder previews a graph this way,
    and the index read operations (`get_index_values`, `get_index_holdings`, ...) make it the key-only
    way to read an index.

    Each operation is validated on its own; the structural rules of a whole index (a trigger first,
    `create_index_holdings` last) do not apply here.

    A table output comes column-wise, `{column: [values]}`, with numbers rounded to 2 decimal places.
    The index read operations take `format: "dict"` for full-precision rows.

    Pass `websocket_id` to stream each operation's result over the WebSocket API as it completes; the
    HTTP answer then cuts every output to 20 rows. **The gateway's integration timeout is 29 seconds**:
    a graph that runs longer loses its HTTP connection while the engine carries on, which is why long
    runs stream.

    A request that runs one operation answers a refusal of that operation with its own status (`402`,
    `403`, `404`); with several operations the answer is `200` and each one's `state` says how it went.

    Args:
        body (ExecuteOperationsBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ExecuteOperationsResponse200]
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
    body: ExecuteOperationsBody,
) -> Error | ExecuteOperationsResponse200 | None:
    """Execute an operation DAG

     Runs an operation graph once and returns each operation's outcome, keyed by operation id. Nothing is
    persisted unless an operation in the graph persists. The workflow builder previews a graph this way,
    and the index read operations (`get_index_values`, `get_index_holdings`, ...) make it the key-only
    way to read an index.

    Each operation is validated on its own; the structural rules of a whole index (a trigger first,
    `create_index_holdings` last) do not apply here.

    A table output comes column-wise, `{column: [values]}`, with numbers rounded to 2 decimal places.
    The index read operations take `format: "dict"` for full-precision rows.

    Pass `websocket_id` to stream each operation's result over the WebSocket API as it completes; the
    HTTP answer then cuts every output to 20 rows. **The gateway's integration timeout is 29 seconds**:
    a graph that runs longer loses its HTTP connection while the engine carries on, which is why long
    runs stream.

    A request that runs one operation answers a refusal of that operation with its own status (`402`,
    `403`, `404`); with several operations the answer is `200` and each one's `state` says how it went.

    Args:
        body (ExecuteOperationsBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ExecuteOperationsResponse200
    """

    return sync_detailed(
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    body: ExecuteOperationsBody,
) -> Response[Error | ExecuteOperationsResponse200]:
    """Execute an operation DAG

     Runs an operation graph once and returns each operation's outcome, keyed by operation id. Nothing is
    persisted unless an operation in the graph persists. The workflow builder previews a graph this way,
    and the index read operations (`get_index_values`, `get_index_holdings`, ...) make it the key-only
    way to read an index.

    Each operation is validated on its own; the structural rules of a whole index (a trigger first,
    `create_index_holdings` last) do not apply here.

    A table output comes column-wise, `{column: [values]}`, with numbers rounded to 2 decimal places.
    The index read operations take `format: "dict"` for full-precision rows.

    Pass `websocket_id` to stream each operation's result over the WebSocket API as it completes; the
    HTTP answer then cuts every output to 20 rows. **The gateway's integration timeout is 29 seconds**:
    a graph that runs longer loses its HTTP connection while the engine carries on, which is why long
    runs stream.

    A request that runs one operation answers a refusal of that operation with its own status (`402`,
    `403`, `404`); with several operations the answer is `200` and each one's `state` says how it went.

    Args:
        body (ExecuteOperationsBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ExecuteOperationsResponse200]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
    body: ExecuteOperationsBody,
) -> Error | ExecuteOperationsResponse200 | None:
    """Execute an operation DAG

     Runs an operation graph once and returns each operation's outcome, keyed by operation id. Nothing is
    persisted unless an operation in the graph persists. The workflow builder previews a graph this way,
    and the index read operations (`get_index_values`, `get_index_holdings`, ...) make it the key-only
    way to read an index.

    Each operation is validated on its own; the structural rules of a whole index (a trigger first,
    `create_index_holdings` last) do not apply here.

    A table output comes column-wise, `{column: [values]}`, with numbers rounded to 2 decimal places.
    The index read operations take `format: "dict"` for full-precision rows.

    Pass `websocket_id` to stream each operation's result over the WebSocket API as it completes; the
    HTTP answer then cuts every output to 20 rows. **The gateway's integration timeout is 29 seconds**:
    a graph that runs longer loses its HTTP connection while the engine carries on, which is why long
    runs stream.

    A request that runs one operation answers a refusal of that operation with its own status (`402`,
    `403`, `404`); with several operations the answer is `200` and each one's `state` says how it went.

    Args:
        body (ExecuteOperationsBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ExecuteOperationsResponse200
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
        )
    ).parsed
