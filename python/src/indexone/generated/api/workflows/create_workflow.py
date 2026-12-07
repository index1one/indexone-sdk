from http import HTTPStatus
from typing import Any

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.create_workflow_body import CreateWorkflowBody
from ...models.create_workflow_response_202 import CreateWorkflowResponse202
from ...models.error import Error
from ...types import Response


def _get_kwargs(
    *,
    body: CreateWorkflowBody,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/workflows",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> CreateWorkflowResponse202 | Error | None:
    if response.status_code == 202:
        response_202 = CreateWorkflowResponse202.from_dict(response.json())

        return response_202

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

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[CreateWorkflowResponse202 | Error]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    body: CreateWorkflowBody,
) -> Response[CreateWorkflowResponse202 | Error]:
    """Create a live workflow

     Creates a live index: validates the workflow, persists it as `stage: "pending"`, and runs the
    backtest and live registration in the background. Returns immediately so the call is never held
    against the gateway's 29-second ceiling.

    Poll `GET /workflows/{workflow_id}` and watch `stage`: `pending` becomes `live` once history is
    written and the index is registered for continuous calculation, or `failed` with a `failure_reason`
    if validation, execution or the empty-index check rejected it. Failed records are kept, not deleted,
    so the reason is readable.

    The body is `{"index_parameters": {...}}`, the same object `POST /simulate` takes; a record from
    `GET /workflows/{workflow_id}` can be sent as it is.

    Pass `websocket_id` to stream progress instead of polling, the same way the console does.

    Args:
        body (CreateWorkflowBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CreateWorkflowResponse202 | Error]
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
    body: CreateWorkflowBody,
) -> CreateWorkflowResponse202 | Error | None:
    """Create a live workflow

     Creates a live index: validates the workflow, persists it as `stage: "pending"`, and runs the
    backtest and live registration in the background. Returns immediately so the call is never held
    against the gateway's 29-second ceiling.

    Poll `GET /workflows/{workflow_id}` and watch `stage`: `pending` becomes `live` once history is
    written and the index is registered for continuous calculation, or `failed` with a `failure_reason`
    if validation, execution or the empty-index check rejected it. Failed records are kept, not deleted,
    so the reason is readable.

    The body is `{"index_parameters": {...}}`, the same object `POST /simulate` takes; a record from
    `GET /workflows/{workflow_id}` can be sent as it is.

    Pass `websocket_id` to stream progress instead of polling, the same way the console does.

    Args:
        body (CreateWorkflowBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CreateWorkflowResponse202 | Error
    """

    return sync_detailed(
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    body: CreateWorkflowBody,
) -> Response[CreateWorkflowResponse202 | Error]:
    """Create a live workflow

     Creates a live index: validates the workflow, persists it as `stage: "pending"`, and runs the
    backtest and live registration in the background. Returns immediately so the call is never held
    against the gateway's 29-second ceiling.

    Poll `GET /workflows/{workflow_id}` and watch `stage`: `pending` becomes `live` once history is
    written and the index is registered for continuous calculation, or `failed` with a `failure_reason`
    if validation, execution or the empty-index check rejected it. Failed records are kept, not deleted,
    so the reason is readable.

    The body is `{"index_parameters": {...}}`, the same object `POST /simulate` takes; a record from
    `GET /workflows/{workflow_id}` can be sent as it is.

    Pass `websocket_id` to stream progress instead of polling, the same way the console does.

    Args:
        body (CreateWorkflowBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CreateWorkflowResponse202 | Error]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
    body: CreateWorkflowBody,
) -> CreateWorkflowResponse202 | Error | None:
    """Create a live workflow

     Creates a live index: validates the workflow, persists it as `stage: "pending"`, and runs the
    backtest and live registration in the background. Returns immediately so the call is never held
    against the gateway's 29-second ceiling.

    Poll `GET /workflows/{workflow_id}` and watch `stage`: `pending` becomes `live` once history is
    written and the index is registered for continuous calculation, or `failed` with a `failure_reason`
    if validation, execution or the empty-index check rejected it. Failed records are kept, not deleted,
    so the reason is readable.

    The body is `{"index_parameters": {...}}`, the same object `POST /simulate` takes; a record from
    `GET /workflows/{workflow_id}` can be sent as it is.

    Pass `websocket_id` to stream progress instead of polling, the same way the console does.

    Args:
        body (CreateWorkflowBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CreateWorkflowResponse202 | Error
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
        )
    ).parsed
