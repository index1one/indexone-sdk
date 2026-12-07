from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.get_team_indices_response_200_item import GetTeamIndicesResponse200Item
from ...types import UNSET, Response, Unset


def _get_kwargs(
    id: str,
    *,
    attributes: str | Unset = UNSET,
    watchlist_include: bool | Unset = UNSET,
    benchmark_include: bool | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["attributes"] = attributes

    params["watchlist_include"] = watchlist_include

    params["benchmark_include"] = benchmark_include

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/teams/{id}/indices".format(
            id=quote(str(id), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Any | Error | list[GetTeamIndicesResponse200Item] | None:
    if response.status_code == 200:
        response_200 = []
        _response_200 = response.json()
        for response_200_item_data in _response_200:
            response_200_item = GetTeamIndicesResponse200Item.from_dict(
                response_200_item_data
            )

            response_200.append(response_200_item)

        return response_200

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
) -> Response[Any | Error | list[GetTeamIndicesResponse200Item]]:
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
    attributes: str | Unset = UNSET,
    watchlist_include: bool | Unset = UNSET,
    benchmark_include: bool | Unset = UNSET,
) -> Response[Any | Error | list[GetTeamIndicesResponse200Item]]:
    """List a team's legacy indices

     Batch-reads the full index records for every id in the team's `indices` map. This covers the
    **legacy** plane only — workflow-plane indices (`idx_...`) are listed with `GET /workflows`.

    Use `attributes` to avoid transferring the entire index definition when you only need a few fields
    for a list view.

    Args:
        id (str):
        attributes (str | Unset):
        watchlist_include (bool | Unset):
        benchmark_include (bool | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | Error | list[GetTeamIndicesResponse200Item]]
    """

    kwargs = _get_kwargs(
        id=id,
        attributes=attributes,
        watchlist_include=watchlist_include,
        benchmark_include=benchmark_include,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    id: str,
    *,
    client: AuthenticatedClient,
    attributes: str | Unset = UNSET,
    watchlist_include: bool | Unset = UNSET,
    benchmark_include: bool | Unset = UNSET,
) -> Any | Error | list[GetTeamIndicesResponse200Item] | None:
    """List a team's legacy indices

     Batch-reads the full index records for every id in the team's `indices` map. This covers the
    **legacy** plane only — workflow-plane indices (`idx_...`) are listed with `GET /workflows`.

    Use `attributes` to avoid transferring the entire index definition when you only need a few fields
    for a list view.

    Args:
        id (str):
        attributes (str | Unset):
        watchlist_include (bool | Unset):
        benchmark_include (bool | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | Error | list[GetTeamIndicesResponse200Item]
    """

    return sync_detailed(
        id=id,
        client=client,
        attributes=attributes,
        watchlist_include=watchlist_include,
        benchmark_include=benchmark_include,
    ).parsed


async def asyncio_detailed(
    id: str,
    *,
    client: AuthenticatedClient,
    attributes: str | Unset = UNSET,
    watchlist_include: bool | Unset = UNSET,
    benchmark_include: bool | Unset = UNSET,
) -> Response[Any | Error | list[GetTeamIndicesResponse200Item]]:
    """List a team's legacy indices

     Batch-reads the full index records for every id in the team's `indices` map. This covers the
    **legacy** plane only — workflow-plane indices (`idx_...`) are listed with `GET /workflows`.

    Use `attributes` to avoid transferring the entire index definition when you only need a few fields
    for a list view.

    Args:
        id (str):
        attributes (str | Unset):
        watchlist_include (bool | Unset):
        benchmark_include (bool | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | Error | list[GetTeamIndicesResponse200Item]]
    """

    kwargs = _get_kwargs(
        id=id,
        attributes=attributes,
        watchlist_include=watchlist_include,
        benchmark_include=benchmark_include,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    id: str,
    *,
    client: AuthenticatedClient,
    attributes: str | Unset = UNSET,
    watchlist_include: bool | Unset = UNSET,
    benchmark_include: bool | Unset = UNSET,
) -> Any | Error | list[GetTeamIndicesResponse200Item] | None:
    """List a team's legacy indices

     Batch-reads the full index records for every id in the team's `indices` map. This covers the
    **legacy** plane only — workflow-plane indices (`idx_...`) are listed with `GET /workflows`.

    Use `attributes` to avoid transferring the entire index definition when you only need a few fields
    for a list view.

    Args:
        id (str):
        attributes (str | Unset):
        watchlist_include (bool | Unset):
        benchmark_include (bool | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | Error | list[GetTeamIndicesResponse200Item]
    """

    return (
        await asyncio_detailed(
            id=id,
            client=client,
            attributes=attributes,
            watchlist_include=watchlist_include,
            benchmark_include=benchmark_include,
        )
    ).parsed
