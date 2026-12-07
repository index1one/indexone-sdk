from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.patch_delivery_body import PatchDeliveryBody
from ...models.patch_delivery_response_200 import PatchDeliveryResponse200
from ...types import Response


def _get_kwargs(
    id: str,
    *,
    body: PatchDeliveryBody,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "patch",
        "url": "/deliveries/{id}".format(
            id=quote(str(id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Any | Error | PatchDeliveryResponse200 | None:
    if response.status_code == 200:
        response_200 = PatchDeliveryResponse200.from_dict(response.json())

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
) -> Response[Any | Error | PatchDeliveryResponse200]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    id: str,
    *,
    client: AuthenticatedClient,
    body: PatchDeliveryBody,
) -> Response[Any | Error | PatchDeliveryResponse200]:
    """Update a delivery

     Partially updates a delivery. **Here `{id}` is the DELIVERY id**, unlike the `GET` on this same
    path, which takes the team id.

    `id`, `type`, `team_id` and `created_at` are blacklisted and dropped. Sending a field with the value
    `null` **removes** that attribute from the row rather than setting it to null — this is how you
    clear an optional config block.

    Every patch notifies the coordinator to reload the delivery, because any field can change execution
    behaviour. Pausing a delivery is done by patching `stage`.

    Args:
        id (str):
        body (PatchDeliveryBody): Any delivery field except `id`, `type`, `team_id` and
            `created_at`. `null` removes an attribute.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | Error | PatchDeliveryResponse200]
    """

    kwargs = _get_kwargs(
        id=id,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    id: str,
    *,
    client: AuthenticatedClient,
    body: PatchDeliveryBody,
) -> Any | Error | PatchDeliveryResponse200 | None:
    """Update a delivery

     Partially updates a delivery. **Here `{id}` is the DELIVERY id**, unlike the `GET` on this same
    path, which takes the team id.

    `id`, `type`, `team_id` and `created_at` are blacklisted and dropped. Sending a field with the value
    `null` **removes** that attribute from the row rather than setting it to null — this is how you
    clear an optional config block.

    Every patch notifies the coordinator to reload the delivery, because any field can change execution
    behaviour. Pausing a delivery is done by patching `stage`.

    Args:
        id (str):
        body (PatchDeliveryBody): Any delivery field except `id`, `type`, `team_id` and
            `created_at`. `null` removes an attribute.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | Error | PatchDeliveryResponse200
    """

    return sync_detailed(
        id=id,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    id: str,
    *,
    client: AuthenticatedClient,
    body: PatchDeliveryBody,
) -> Response[Any | Error | PatchDeliveryResponse200]:
    """Update a delivery

     Partially updates a delivery. **Here `{id}` is the DELIVERY id**, unlike the `GET` on this same
    path, which takes the team id.

    `id`, `type`, `team_id` and `created_at` are blacklisted and dropped. Sending a field with the value
    `null` **removes** that attribute from the row rather than setting it to null — this is how you
    clear an optional config block.

    Every patch notifies the coordinator to reload the delivery, because any field can change execution
    behaviour. Pausing a delivery is done by patching `stage`.

    Args:
        id (str):
        body (PatchDeliveryBody): Any delivery field except `id`, `type`, `team_id` and
            `created_at`. `null` removes an attribute.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | Error | PatchDeliveryResponse200]
    """

    kwargs = _get_kwargs(
        id=id,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    id: str,
    *,
    client: AuthenticatedClient,
    body: PatchDeliveryBody,
) -> Any | Error | PatchDeliveryResponse200 | None:
    """Update a delivery

     Partially updates a delivery. **Here `{id}` is the DELIVERY id**, unlike the `GET` on this same
    path, which takes the team id.

    `id`, `type`, `team_id` and `created_at` are blacklisted and dropped. Sending a field with the value
    `null` **removes** that attribute from the row rather than setting it to null — this is how you
    clear an optional config block.

    Every patch notifies the coordinator to reload the delivery, because any field can change execution
    behaviour. Pausing a delivery is done by patching `stage`.

    Args:
        id (str):
        body (PatchDeliveryBody): Any delivery field except `id`, `type`, `team_id` and
            `created_at`. `null` removes an attribute.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | Error | PatchDeliveryResponse200
    """

    return (
        await asyncio_detailed(
            id=id,
            client=client,
            body=body,
        )
    ).parsed
