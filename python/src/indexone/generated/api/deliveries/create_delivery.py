from http import HTTPStatus
from typing import Any, cast

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.create_delivery_body import CreateDeliveryBody
from ...models.create_delivery_response_200 import CreateDeliveryResponse200
from ...models.error import Error
from ...types import Response


def _get_kwargs(
    *,
    body: CreateDeliveryBody,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/deliveries",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Any | CreateDeliveryResponse200 | Error | None:
    if response.status_code == 200:
        response_200 = CreateDeliveryResponse200.from_dict(response.json())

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
) -> Response[Any | CreateDeliveryResponse200 | Error]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    body: CreateDeliveryBody,
) -> Response[Any | CreateDeliveryResponse200 | Error]:
    """Create a delivery

     Creates a delivery rule: a schedule plus a payload plus a destination. Deliveries are workflow-
    engine rows in their own table and are picked up by the same execution coordinator as workflows, so
    a delivery behaves exactly like a workflow at runtime.

    A delivery **is** an ordinary workflow: `operations` is a plain list of operation nodes, exactly as
    a workflow stores them, and nothing is expanded at run time. Two shapes cover everything:

    - **Standard** — `trigger -> index_panel -> send_<channel>`, where the channel is `send_email`,
    `send_webhook`, `send_sftp` or `send_s3`. The trigger is `index_event_trigger` (fires when a target
    index publishes `value_eod`, `universe`, `weighting` or `holdings`), `trigger` (cron) or
    `manual_trigger`. The console's one-click form writes and reads back exactly these nodes, so the
    workflow builder shows what actually runs.
    - **Partner** — `trigger -> send_<partner>` (`send_alphabot`, `send_alphathena`, `send_stratifi`,
    `send_refinitiv`). A partner operation is the whole flow — it reads the data, formats it the one way
    that partner accepts and sends it over the one transport that partner speaks — so there is no
    `index_panel` node; you supply only the per-index account binding, such as `ric_map` for LSEG.

    `operations` is required. Every operation and its parameters are listed in the live catalog at `GET
    /schema`.

    The new delivery is linked into the team's `deliveries` map and the coordinator is notified
    immediately, so a `live` delivery with an `index_event` trigger can fire the same day. Note the
    success status is **200, not 201**.

    Args:
        body (CreateDeliveryBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | CreateDeliveryResponse200 | Error]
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
    body: CreateDeliveryBody,
) -> Any | CreateDeliveryResponse200 | Error | None:
    """Create a delivery

     Creates a delivery rule: a schedule plus a payload plus a destination. Deliveries are workflow-
    engine rows in their own table and are picked up by the same execution coordinator as workflows, so
    a delivery behaves exactly like a workflow at runtime.

    A delivery **is** an ordinary workflow: `operations` is a plain list of operation nodes, exactly as
    a workflow stores them, and nothing is expanded at run time. Two shapes cover everything:

    - **Standard** — `trigger -> index_panel -> send_<channel>`, where the channel is `send_email`,
    `send_webhook`, `send_sftp` or `send_s3`. The trigger is `index_event_trigger` (fires when a target
    index publishes `value_eod`, `universe`, `weighting` or `holdings`), `trigger` (cron) or
    `manual_trigger`. The console's one-click form writes and reads back exactly these nodes, so the
    workflow builder shows what actually runs.
    - **Partner** — `trigger -> send_<partner>` (`send_alphabot`, `send_alphathena`, `send_stratifi`,
    `send_refinitiv`). A partner operation is the whole flow — it reads the data, formats it the one way
    that partner accepts and sends it over the one transport that partner speaks — so there is no
    `index_panel` node; you supply only the per-index account binding, such as `ric_map` for LSEG.

    `operations` is required. Every operation and its parameters are listed in the live catalog at `GET
    /schema`.

    The new delivery is linked into the team's `deliveries` map and the coordinator is notified
    immediately, so a `live` delivery with an `index_event` trigger can fire the same day. Note the
    success status is **200, not 201**.

    Args:
        body (CreateDeliveryBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | CreateDeliveryResponse200 | Error
    """

    return sync_detailed(
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    body: CreateDeliveryBody,
) -> Response[Any | CreateDeliveryResponse200 | Error]:
    """Create a delivery

     Creates a delivery rule: a schedule plus a payload plus a destination. Deliveries are workflow-
    engine rows in their own table and are picked up by the same execution coordinator as workflows, so
    a delivery behaves exactly like a workflow at runtime.

    A delivery **is** an ordinary workflow: `operations` is a plain list of operation nodes, exactly as
    a workflow stores them, and nothing is expanded at run time. Two shapes cover everything:

    - **Standard** — `trigger -> index_panel -> send_<channel>`, where the channel is `send_email`,
    `send_webhook`, `send_sftp` or `send_s3`. The trigger is `index_event_trigger` (fires when a target
    index publishes `value_eod`, `universe`, `weighting` or `holdings`), `trigger` (cron) or
    `manual_trigger`. The console's one-click form writes and reads back exactly these nodes, so the
    workflow builder shows what actually runs.
    - **Partner** — `trigger -> send_<partner>` (`send_alphabot`, `send_alphathena`, `send_stratifi`,
    `send_refinitiv`). A partner operation is the whole flow — it reads the data, formats it the one way
    that partner accepts and sends it over the one transport that partner speaks — so there is no
    `index_panel` node; you supply only the per-index account binding, such as `ric_map` for LSEG.

    `operations` is required. Every operation and its parameters are listed in the live catalog at `GET
    /schema`.

    The new delivery is linked into the team's `deliveries` map and the coordinator is notified
    immediately, so a `live` delivery with an `index_event` trigger can fire the same day. Note the
    success status is **200, not 201**.

    Args:
        body (CreateDeliveryBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | CreateDeliveryResponse200 | Error]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
    body: CreateDeliveryBody,
) -> Any | CreateDeliveryResponse200 | Error | None:
    """Create a delivery

     Creates a delivery rule: a schedule plus a payload plus a destination. Deliveries are workflow-
    engine rows in their own table and are picked up by the same execution coordinator as workflows, so
    a delivery behaves exactly like a workflow at runtime.

    A delivery **is** an ordinary workflow: `operations` is a plain list of operation nodes, exactly as
    a workflow stores them, and nothing is expanded at run time. Two shapes cover everything:

    - **Standard** — `trigger -> index_panel -> send_<channel>`, where the channel is `send_email`,
    `send_webhook`, `send_sftp` or `send_s3`. The trigger is `index_event_trigger` (fires when a target
    index publishes `value_eod`, `universe`, `weighting` or `holdings`), `trigger` (cron) or
    `manual_trigger`. The console's one-click form writes and reads back exactly these nodes, so the
    workflow builder shows what actually runs.
    - **Partner** — `trigger -> send_<partner>` (`send_alphabot`, `send_alphathena`, `send_stratifi`,
    `send_refinitiv`). A partner operation is the whole flow — it reads the data, formats it the one way
    that partner accepts and sends it over the one transport that partner speaks — so there is no
    `index_panel` node; you supply only the per-index account binding, such as `ric_map` for LSEG.

    `operations` is required. Every operation and its parameters are listed in the live catalog at `GET
    /schema`.

    The new delivery is linked into the team's `deliveries` map and the coordinator is notified
    immediately, so a `live` delivery with an `index_event` trigger can fire the same day. Note the
    success status is **200, not 201**.

    Args:
        body (CreateDeliveryBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | CreateDeliveryResponse200 | Error
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
        )
    ).parsed
