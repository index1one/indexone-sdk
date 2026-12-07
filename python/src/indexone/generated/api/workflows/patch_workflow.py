from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.patch_workflow_body import PatchWorkflowBody
from ...models.patch_workflow_response_200 import PatchWorkflowResponse200
from ...types import Response


def _get_kwargs(
    workflow_id: str,
    *,
    body: PatchWorkflowBody,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "patch",
        "url": "/workflows/{workflow_id}".format(
            workflow_id=quote(str(workflow_id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Any | Error | PatchWorkflowResponse200 | None:
    if response.status_code == 200:
        response_200 = PatchWorkflowResponse200.from_dict(response.json())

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

    if response.status_code == 409:
        response_409 = Error.from_dict(response.json())

        return response_409

    if response.status_code == 422:
        response_422 = Error.from_dict(response.json())

        return response_422

    if response.status_code == 429:
        response_429 = cast(Any, None)
        return response_429

    if response.status_code == 503:
        response_503 = Error.from_dict(response.json())

        return response_503

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[Any | Error | PatchWorkflowResponse200]:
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
    body: PatchWorkflowBody,
) -> Response[Any | Error | PatchWorkflowResponse200]:
    """Update, stop or start a workflow

     Partially updates a workflow row, or stops and starts it.

    **To stop or start, send `stage` on its own.** `stopped` takes a live index off the schedule, closes
    it to everyone outside its team and takes it out of your plan's count. Deliveries send nothing for
    it until it is back. `live` puts a stopped index back: the answer says `pending` while the gap is
    replayed and merged, with no review. Poll `GET /workflows/{workflow_id}` until `stage` is `live`, or
    `stopped` with a `failure_reason`. A draft cannot go live this way: that is `POST /workflows`.

    The fields `id`, `team_id`, `created_at` and `live_calc_start` are silently dropped from the patch,
    and so is `stage` beside other fields, so a whole record can be sent back.

    When the patch touches `operations`, `updated_at` is refreshed and a `workflow_updated` trigger is
    posted to the coordinator so the running schedule reloads; the outcome of that notification is
    reported back in `trigger_notification`.

    The caller must belong to a team that owns the workflow, or be a site admin.

    Args:
        workflow_id (str):
        body (PatchWorkflowBody): Any workflow field except `id`, `team_id`, `created_at` and
            `live_calc_start`, or `stage` on its own.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | Error | PatchWorkflowResponse200]
    """

    kwargs = _get_kwargs(
        workflow_id=workflow_id,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    workflow_id: str,
    *,
    client: AuthenticatedClient,
    body: PatchWorkflowBody,
) -> Any | Error | PatchWorkflowResponse200 | None:
    """Update, stop or start a workflow

     Partially updates a workflow row, or stops and starts it.

    **To stop or start, send `stage` on its own.** `stopped` takes a live index off the schedule, closes
    it to everyone outside its team and takes it out of your plan's count. Deliveries send nothing for
    it until it is back. `live` puts a stopped index back: the answer says `pending` while the gap is
    replayed and merged, with no review. Poll `GET /workflows/{workflow_id}` until `stage` is `live`, or
    `stopped` with a `failure_reason`. A draft cannot go live this way: that is `POST /workflows`.

    The fields `id`, `team_id`, `created_at` and `live_calc_start` are silently dropped from the patch,
    and so is `stage` beside other fields, so a whole record can be sent back.

    When the patch touches `operations`, `updated_at` is refreshed and a `workflow_updated` trigger is
    posted to the coordinator so the running schedule reloads; the outcome of that notification is
    reported back in `trigger_notification`.

    The caller must belong to a team that owns the workflow, or be a site admin.

    Args:
        workflow_id (str):
        body (PatchWorkflowBody): Any workflow field except `id`, `team_id`, `created_at` and
            `live_calc_start`, or `stage` on its own.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | Error | PatchWorkflowResponse200
    """

    return sync_detailed(
        workflow_id=workflow_id,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    workflow_id: str,
    *,
    client: AuthenticatedClient,
    body: PatchWorkflowBody,
) -> Response[Any | Error | PatchWorkflowResponse200]:
    """Update, stop or start a workflow

     Partially updates a workflow row, or stops and starts it.

    **To stop or start, send `stage` on its own.** `stopped` takes a live index off the schedule, closes
    it to everyone outside its team and takes it out of your plan's count. Deliveries send nothing for
    it until it is back. `live` puts a stopped index back: the answer says `pending` while the gap is
    replayed and merged, with no review. Poll `GET /workflows/{workflow_id}` until `stage` is `live`, or
    `stopped` with a `failure_reason`. A draft cannot go live this way: that is `POST /workflows`.

    The fields `id`, `team_id`, `created_at` and `live_calc_start` are silently dropped from the patch,
    and so is `stage` beside other fields, so a whole record can be sent back.

    When the patch touches `operations`, `updated_at` is refreshed and a `workflow_updated` trigger is
    posted to the coordinator so the running schedule reloads; the outcome of that notification is
    reported back in `trigger_notification`.

    The caller must belong to a team that owns the workflow, or be a site admin.

    Args:
        workflow_id (str):
        body (PatchWorkflowBody): Any workflow field except `id`, `team_id`, `created_at` and
            `live_calc_start`, or `stage` on its own.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | Error | PatchWorkflowResponse200]
    """

    kwargs = _get_kwargs(
        workflow_id=workflow_id,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    workflow_id: str,
    *,
    client: AuthenticatedClient,
    body: PatchWorkflowBody,
) -> Any | Error | PatchWorkflowResponse200 | None:
    """Update, stop or start a workflow

     Partially updates a workflow row, or stops and starts it.

    **To stop or start, send `stage` on its own.** `stopped` takes a live index off the schedule, closes
    it to everyone outside its team and takes it out of your plan's count. Deliveries send nothing for
    it until it is back. `live` puts a stopped index back: the answer says `pending` while the gap is
    replayed and merged, with no review. Poll `GET /workflows/{workflow_id}` until `stage` is `live`, or
    `stopped` with a `failure_reason`. A draft cannot go live this way: that is `POST /workflows`.

    The fields `id`, `team_id`, `created_at` and `live_calc_start` are silently dropped from the patch,
    and so is `stage` beside other fields, so a whole record can be sent back.

    When the patch touches `operations`, `updated_at` is refreshed and a `workflow_updated` trigger is
    posted to the coordinator so the running schedule reloads; the outcome of that notification is
    reported back in `trigger_notification`.

    The caller must belong to a team that owns the workflow, or be a site admin.

    Args:
        workflow_id (str):
        body (PatchWorkflowBody): Any workflow field except `id`, `team_id`, `created_at` and
            `live_calc_start`, or `stage` on its own.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | Error | PatchWorkflowResponse200
    """

    return (
        await asyncio_detailed(
            workflow_id=workflow_id,
            client=client,
            body=body,
        )
    ).parsed
