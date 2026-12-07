from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.list_workflow_executions_response_200_item import (
    ListWorkflowExecutionsResponse200Item,
)
from ...types import Response


def _get_kwargs(
    workflow_id: str,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/workflows/{workflow_id}/executions".format(
            workflow_id=quote(str(workflow_id), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Any | Error | list[ListWorkflowExecutionsResponse200Item] | None:
    if response.status_code == 200:
        response_200 = []
        _response_200 = response.json()
        for response_200_item_data in _response_200:
            response_200_item = ListWorkflowExecutionsResponse200Item.from_dict(
                response_200_item_data
            )

            response_200.append(response_200_item)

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

    if response.status_code == 429:
        response_429 = cast(Any, None)
        return response_429

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[Any | Error | list[ListWorkflowExecutionsResponse200Item]]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    workflow_id: str,
    *,
    client: AuthenticatedClient,
) -> Response[Any | Error | list[ListWorkflowExecutionsResponse200Item]]:
    """List a workflow's executions

     Returns the workflow's **entire** execution history from the `{stage}-executions` table — there is
    no limit or cursor parameter, so for a long-running live index this response can be large.

    Each row is one execution group: its `state`, the `request_context` timings (`registered_time`,
    `execution_time`, `execution_mode`), `next_execution_time`, and `last_error` when it failed. Note
    that per-group durations are not stored — they are inferred by comparing a group's `execution_time`
    to its successor's `registered_time`.

    Args:
        workflow_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | Error | list[ListWorkflowExecutionsResponse200Item]]
    """

    kwargs = _get_kwargs(
        workflow_id=workflow_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    workflow_id: str,
    *,
    client: AuthenticatedClient,
) -> Any | Error | list[ListWorkflowExecutionsResponse200Item] | None:
    """List a workflow's executions

     Returns the workflow's **entire** execution history from the `{stage}-executions` table — there is
    no limit or cursor parameter, so for a long-running live index this response can be large.

    Each row is one execution group: its `state`, the `request_context` timings (`registered_time`,
    `execution_time`, `execution_mode`), `next_execution_time`, and `last_error` when it failed. Note
    that per-group durations are not stored — they are inferred by comparing a group's `execution_time`
    to its successor's `registered_time`.

    Args:
        workflow_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | Error | list[ListWorkflowExecutionsResponse200Item]
    """

    return sync_detailed(
        workflow_id=workflow_id,
        client=client,
    ).parsed


async def asyncio_detailed(
    workflow_id: str,
    *,
    client: AuthenticatedClient,
) -> Response[Any | Error | list[ListWorkflowExecutionsResponse200Item]]:
    """List a workflow's executions

     Returns the workflow's **entire** execution history from the `{stage}-executions` table — there is
    no limit or cursor parameter, so for a long-running live index this response can be large.

    Each row is one execution group: its `state`, the `request_context` timings (`registered_time`,
    `execution_time`, `execution_mode`), `next_execution_time`, and `last_error` when it failed. Note
    that per-group durations are not stored — they are inferred by comparing a group's `execution_time`
    to its successor's `registered_time`.

    Args:
        workflow_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | Error | list[ListWorkflowExecutionsResponse200Item]]
    """

    kwargs = _get_kwargs(
        workflow_id=workflow_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    workflow_id: str,
    *,
    client: AuthenticatedClient,
) -> Any | Error | list[ListWorkflowExecutionsResponse200Item] | None:
    """List a workflow's executions

     Returns the workflow's **entire** execution history from the `{stage}-executions` table — there is
    no limit or cursor parameter, so for a long-running live index this response can be large.

    Each row is one execution group: its `state`, the `request_context` timings (`registered_time`,
    `execution_time`, `execution_mode`), `next_execution_time`, and `last_error` when it failed. Note
    that per-group durations are not stored — they are inferred by comparing a group's `execution_time`
    to its successor's `registered_time`.

    Args:
        workflow_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | Error | list[ListWorkflowExecutionsResponse200Item]
    """

    return (
        await asyncio_detailed(
            workflow_id=workflow_id,
            client=client,
        )
    ).parsed
