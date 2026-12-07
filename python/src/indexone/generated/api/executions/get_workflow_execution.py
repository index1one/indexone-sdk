from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.get_workflow_execution_response_200 import (
    GetWorkflowExecutionResponse200,
)
from ...types import Response


def _get_kwargs(
    workflow_id: str,
    execution_id: str,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/workflows/{workflow_id}/executions/{execution_id}".format(
            workflow_id=quote(str(workflow_id), safe=""),
            execution_id=quote(str(execution_id), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Any | Error | GetWorkflowExecutionResponse200 | None:
    if response.status_code == 200:
        response_200 = GetWorkflowExecutionResponse200.from_dict(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = Error.from_dict(response.json())

        return response_400

    if response.status_code == 401:
        response_401 = Error.from_dict(response.json())

        return response_401

    if response.status_code == 403:
        response_403 = Error.from_dict(response.json())

        return response_403

    if response.status_code == 404:
        response_404 = Error.from_dict(response.json())

        return response_404

    if response.status_code == 429:
        response_429 = cast(Any, None)
        return response_429

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[Any | Error | GetWorkflowExecutionResponse200]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    workflow_id: str,
    execution_id: str,
    *,
    client: AuthenticatedClient,
) -> Response[Any | Error | GetWorkflowExecutionResponse200]:
    """Get one execution

     Returns a single execution row in full, including the resolved `operations` DAG as it was executed
    and each operation's output state. This is the endpoint to use when debugging a failed run —
    `last_error` on the list endpoint tells you *that* it broke, this one tells you *where*.

    The execution is returned wrapped: `{"execution": {...}}`.

    Args:
        workflow_id (str):
        execution_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | Error | GetWorkflowExecutionResponse200]
    """

    kwargs = _get_kwargs(
        workflow_id=workflow_id,
        execution_id=execution_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    workflow_id: str,
    execution_id: str,
    *,
    client: AuthenticatedClient,
) -> Any | Error | GetWorkflowExecutionResponse200 | None:
    """Get one execution

     Returns a single execution row in full, including the resolved `operations` DAG as it was executed
    and each operation's output state. This is the endpoint to use when debugging a failed run —
    `last_error` on the list endpoint tells you *that* it broke, this one tells you *where*.

    The execution is returned wrapped: `{"execution": {...}}`.

    Args:
        workflow_id (str):
        execution_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | Error | GetWorkflowExecutionResponse200
    """

    return sync_detailed(
        workflow_id=workflow_id,
        execution_id=execution_id,
        client=client,
    ).parsed


async def asyncio_detailed(
    workflow_id: str,
    execution_id: str,
    *,
    client: AuthenticatedClient,
) -> Response[Any | Error | GetWorkflowExecutionResponse200]:
    """Get one execution

     Returns a single execution row in full, including the resolved `operations` DAG as it was executed
    and each operation's output state. This is the endpoint to use when debugging a failed run —
    `last_error` on the list endpoint tells you *that* it broke, this one tells you *where*.

    The execution is returned wrapped: `{"execution": {...}}`.

    Args:
        workflow_id (str):
        execution_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | Error | GetWorkflowExecutionResponse200]
    """

    kwargs = _get_kwargs(
        workflow_id=workflow_id,
        execution_id=execution_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    workflow_id: str,
    execution_id: str,
    *,
    client: AuthenticatedClient,
) -> Any | Error | GetWorkflowExecutionResponse200 | None:
    """Get one execution

     Returns a single execution row in full, including the resolved `operations` DAG as it was executed
    and each operation's output state. This is the endpoint to use when debugging a failed run —
    `last_error` on the list endpoint tells you *that* it broke, this one tells you *where*.

    The execution is returned wrapped: `{"execution": {...}}`.

    Args:
        workflow_id (str):
        execution_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | Error | GetWorkflowExecutionResponse200
    """

    return (
        await asyncio_detailed(
            workflow_id=workflow_id,
            execution_id=execution_id,
            client=client,
        )
    ).parsed
