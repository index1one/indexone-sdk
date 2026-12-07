from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.delete_workflow_response_200 import DeleteWorkflowResponse200
from ...models.error import Error
from ...types import Response


def _get_kwargs(
    workflow_id: str,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "delete",
        "url": "/workflows/{workflow_id}".format(
            workflow_id=quote(str(workflow_id), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Any | DeleteWorkflowResponse200 | Error | None:
    if response.status_code == 200:
        response_200 = DeleteWorkflowResponse200.from_dict(response.json())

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
) -> Response[Any | DeleteWorkflowResponse200 | Error]:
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
) -> Response[Any | DeleteWorkflowResponse200 | Error]:
    """Delete a workflow and all its data

     Permanently deletes the workflow **and every row it produced**. This is not reversible and there is
    no soft-delete window.

    The sequence is: delete the workflow row, so the coordinator cannot re-arm it; notify the
    coordinator (`workflow_deleted`) so it stops scheduling; delete every row of `index-holdings`,
    `index-values-eod`, `index-weightings`, `index-universes`, `index-corporate-actions` and its
    `executions` history in parallel; unlink it from its teams.

    The response reports how many rows were deleted per table.

    Args:
        workflow_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | DeleteWorkflowResponse200 | Error]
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
) -> Any | DeleteWorkflowResponse200 | Error | None:
    """Delete a workflow and all its data

     Permanently deletes the workflow **and every row it produced**. This is not reversible and there is
    no soft-delete window.

    The sequence is: delete the workflow row, so the coordinator cannot re-arm it; notify the
    coordinator (`workflow_deleted`) so it stops scheduling; delete every row of `index-holdings`,
    `index-values-eod`, `index-weightings`, `index-universes`, `index-corporate-actions` and its
    `executions` history in parallel; unlink it from its teams.

    The response reports how many rows were deleted per table.

    Args:
        workflow_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | DeleteWorkflowResponse200 | Error
    """

    return sync_detailed(
        workflow_id=workflow_id,
        client=client,
    ).parsed


async def asyncio_detailed(
    workflow_id: str,
    *,
    client: AuthenticatedClient,
) -> Response[Any | DeleteWorkflowResponse200 | Error]:
    """Delete a workflow and all its data

     Permanently deletes the workflow **and every row it produced**. This is not reversible and there is
    no soft-delete window.

    The sequence is: delete the workflow row, so the coordinator cannot re-arm it; notify the
    coordinator (`workflow_deleted`) so it stops scheduling; delete every row of `index-holdings`,
    `index-values-eod`, `index-weightings`, `index-universes`, `index-corporate-actions` and its
    `executions` history in parallel; unlink it from its teams.

    The response reports how many rows were deleted per table.

    Args:
        workflow_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | DeleteWorkflowResponse200 | Error]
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
) -> Any | DeleteWorkflowResponse200 | Error | None:
    """Delete a workflow and all its data

     Permanently deletes the workflow **and every row it produced**. This is not reversible and there is
    no soft-delete window.

    The sequence is: delete the workflow row, so the coordinator cannot re-arm it; notify the
    coordinator (`workflow_deleted`) so it stops scheduling; delete every row of `index-holdings`,
    `index-values-eod`, `index-weightings`, `index-universes`, `index-corporate-actions` and its
    `executions` history in parallel; unlink it from its teams.

    The response reports how many rows were deleted per table.

    Args:
        workflow_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | DeleteWorkflowResponse200 | Error
    """

    return (
        await asyncio_detailed(
            workflow_id=workflow_id,
            client=client,
        )
    ).parsed
