from http import HTTPStatus
from typing import Any, cast

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.list_datasets_response_200_item import ListDatasetsResponse200Item
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    team_id: str | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["team_id"] = team_id

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/dataset",
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Any | Error | list[ListDatasetsResponse200Item] | None:
    if response.status_code == 200:
        response_200 = []
        _response_200 = response.json()
        for response_200_item_data in _response_200:
            response_200_item = ListDatasetsResponse200Item.from_dict(
                response_200_item_data
            )

            response_200.append(response_200_item)

        return response_200

    if response.status_code == 401:
        response_401 = Error.from_dict(response.json())

        return response_401

    if response.status_code == 403:
        response_403 = cast(Any, None)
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
) -> Response[Any | Error | list[ListDatasetsResponse200Item]]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    team_id: str | Unset = UNSET,
) -> Response[Any | Error | list[ListDatasetsResponse200Item]]:
    """List datasets

     Lists the datasets belonging to a team, newest first.

    The datasets table is keyed on `id` alone with no secondary index, so it cannot be queried by team.
    This reads the `datasets` map held on the team record — the same source the console list and the MCP
    `list_datasets` tool use — which is why `team_id` is required rather than inferred.

    Added 2026-07-21. Before that there was no collection route and callers had to read the team record
    themselves via `GET /teams/{id}`.

    Args:
        team_id (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | Error | list[ListDatasetsResponse200Item]]
    """

    kwargs = _get_kwargs(
        team_id=team_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient,
    team_id: str | Unset = UNSET,
) -> Any | Error | list[ListDatasetsResponse200Item] | None:
    """List datasets

     Lists the datasets belonging to a team, newest first.

    The datasets table is keyed on `id` alone with no secondary index, so it cannot be queried by team.
    This reads the `datasets` map held on the team record — the same source the console list and the MCP
    `list_datasets` tool use — which is why `team_id` is required rather than inferred.

    Added 2026-07-21. Before that there was no collection route and callers had to read the team record
    themselves via `GET /teams/{id}`.

    Args:
        team_id (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | Error | list[ListDatasetsResponse200Item]
    """

    return sync_detailed(
        client=client,
        team_id=team_id,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    team_id: str | Unset = UNSET,
) -> Response[Any | Error | list[ListDatasetsResponse200Item]]:
    """List datasets

     Lists the datasets belonging to a team, newest first.

    The datasets table is keyed on `id` alone with no secondary index, so it cannot be queried by team.
    This reads the `datasets` map held on the team record — the same source the console list and the MCP
    `list_datasets` tool use — which is why `team_id` is required rather than inferred.

    Added 2026-07-21. Before that there was no collection route and callers had to read the team record
    themselves via `GET /teams/{id}`.

    Args:
        team_id (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | Error | list[ListDatasetsResponse200Item]]
    """

    kwargs = _get_kwargs(
        team_id=team_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
    team_id: str | Unset = UNSET,
) -> Any | Error | list[ListDatasetsResponse200Item] | None:
    """List datasets

     Lists the datasets belonging to a team, newest first.

    The datasets table is keyed on `id` alone with no secondary index, so it cannot be queried by team.
    This reads the `datasets` map held on the team record — the same source the console list and the MCP
    `list_datasets` tool use — which is why `team_id` is required rather than inferred.

    Added 2026-07-21. Before that there was no collection route and callers had to read the team record
    themselves via `GET /teams/{id}`.

    Args:
        team_id (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | Error | list[ListDatasetsResponse200Item]
    """

    return (
        await asyncio_detailed(
            client=client,
            team_id=team_id,
        )
    ).parsed
