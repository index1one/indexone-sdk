from http import HTTPStatus
from typing import Any, cast

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.get_self_response_200 import GetSelfResponse200
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    team_id: str | Unset = UNSET,
    include_team: bool | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["team_id"] = team_id

    params["include_team"] = include_team

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/self",
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Any | Error | GetSelfResponse200 | None:
    if response.status_code == 200:
        response_200 = GetSelfResponse200.from_dict(response.json())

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
) -> Response[Any | Error | GetSelfResponse200]:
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
    include_team: bool | Unset = UNSET,
) -> Response[Any | Error | GetSelfResponse200]:
    """Get the authenticated user

     Returns the caller's user record, resolved from the `sub` claim of the Cognito id token — there is
    no user-id parameter, you always get yourself. Also stamps `last_active` on the record.

    Use `include_team=true` to avoid a follow-up `GET /teams/{id}`: the full team record (subscription,
    members, workflows, deliveries, datasets) is attached as `team_data`.

    Args:
        team_id (str | Unset):
        include_team (bool | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | Error | GetSelfResponse200]
    """

    kwargs = _get_kwargs(
        team_id=team_id,
        include_team=include_team,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient,
    team_id: str | Unset = UNSET,
    include_team: bool | Unset = UNSET,
) -> Any | Error | GetSelfResponse200 | None:
    """Get the authenticated user

     Returns the caller's user record, resolved from the `sub` claim of the Cognito id token — there is
    no user-id parameter, you always get yourself. Also stamps `last_active` on the record.

    Use `include_team=true` to avoid a follow-up `GET /teams/{id}`: the full team record (subscription,
    members, workflows, deliveries, datasets) is attached as `team_data`.

    Args:
        team_id (str | Unset):
        include_team (bool | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | Error | GetSelfResponse200
    """

    return sync_detailed(
        client=client,
        team_id=team_id,
        include_team=include_team,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    team_id: str | Unset = UNSET,
    include_team: bool | Unset = UNSET,
) -> Response[Any | Error | GetSelfResponse200]:
    """Get the authenticated user

     Returns the caller's user record, resolved from the `sub` claim of the Cognito id token — there is
    no user-id parameter, you always get yourself. Also stamps `last_active` on the record.

    Use `include_team=true` to avoid a follow-up `GET /teams/{id}`: the full team record (subscription,
    members, workflows, deliveries, datasets) is attached as `team_data`.

    Args:
        team_id (str | Unset):
        include_team (bool | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | Error | GetSelfResponse200]
    """

    kwargs = _get_kwargs(
        team_id=team_id,
        include_team=include_team,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
    team_id: str | Unset = UNSET,
    include_team: bool | Unset = UNSET,
) -> Any | Error | GetSelfResponse200 | None:
    """Get the authenticated user

     Returns the caller's user record, resolved from the `sub` claim of the Cognito id token — there is
    no user-id parameter, you always get yourself. Also stamps `last_active` on the record.

    Use `include_team=true` to avoid a follow-up `GET /teams/{id}`: the full team record (subscription,
    members, workflows, deliveries, datasets) is attached as `team_data`.

    Args:
        team_id (str | Unset):
        include_team (bool | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | Error | GetSelfResponse200
    """

    return (
        await asyncio_detailed(
            client=client,
            team_id=team_id,
            include_team=include_team,
        )
    ).parsed
