from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.list_team_deliveries_response_200_item import (
    ListTeamDeliveriesResponse200Item,
)
from ...types import Response


def _get_kwargs(
    id: str,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/deliveries/{id}".format(
            id=quote(str(id), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Any | Error | list[ListTeamDeliveriesResponse200Item] | None:
    if response.status_code == 200:
        response_200 = []
        _response_200 = response.json()
        for response_200_item_data in _response_200:
            response_200_item = ListTeamDeliveriesResponse200Item.from_dict(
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
) -> Response[Any | Error | list[ListTeamDeliveriesResponse200Item]]:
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
) -> Response[Any | Error | list[ListTeamDeliveriesResponse200Item]]:
    """List a team's deliveries

     Returns the full delivery records for every delivery the team owns.

    **`{id}` is the TEAM id, not a delivery id** — the same convention as `GET /workflows/{id}`, and the
    reason `PATCH`/`DELETE` on this same path mean something different (those take the delivery id).
    There is no route that fetches a single delivery by its own id.

    Returns `[]` when the team has no deliveries.

    Args:
        id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | Error | list[ListTeamDeliveriesResponse200Item]]
    """

    kwargs = _get_kwargs(
        id=id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    id: str,
    *,
    client: AuthenticatedClient,
) -> Any | Error | list[ListTeamDeliveriesResponse200Item] | None:
    """List a team's deliveries

     Returns the full delivery records for every delivery the team owns.

    **`{id}` is the TEAM id, not a delivery id** — the same convention as `GET /workflows/{id}`, and the
    reason `PATCH`/`DELETE` on this same path mean something different (those take the delivery id).
    There is no route that fetches a single delivery by its own id.

    Returns `[]` when the team has no deliveries.

    Args:
        id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | Error | list[ListTeamDeliveriesResponse200Item]
    """

    return sync_detailed(
        id=id,
        client=client,
    ).parsed


async def asyncio_detailed(
    id: str,
    *,
    client: AuthenticatedClient,
) -> Response[Any | Error | list[ListTeamDeliveriesResponse200Item]]:
    """List a team's deliveries

     Returns the full delivery records for every delivery the team owns.

    **`{id}` is the TEAM id, not a delivery id** — the same convention as `GET /workflows/{id}`, and the
    reason `PATCH`/`DELETE` on this same path mean something different (those take the delivery id).
    There is no route that fetches a single delivery by its own id.

    Returns `[]` when the team has no deliveries.

    Args:
        id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | Error | list[ListTeamDeliveriesResponse200Item]]
    """

    kwargs = _get_kwargs(
        id=id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    id: str,
    *,
    client: AuthenticatedClient,
) -> Any | Error | list[ListTeamDeliveriesResponse200Item] | None:
    """List a team's deliveries

     Returns the full delivery records for every delivery the team owns.

    **`{id}` is the TEAM id, not a delivery id** — the same convention as `GET /workflows/{id}`, and the
    reason `PATCH`/`DELETE` on this same path mean something different (those take the delivery id).
    There is no route that fetches a single delivery by its own id.

    Returns `[]` when the team has no deliveries.

    Args:
        id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | Error | list[ListTeamDeliveriesResponse200Item]
    """

    return (
        await asyncio_detailed(
            id=id,
            client=client,
        )
    ).parsed
