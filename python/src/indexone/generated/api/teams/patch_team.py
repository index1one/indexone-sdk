from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.patch_team_body import PatchTeamBody
from ...models.patch_team_response_200 import PatchTeamResponse200
from ...types import Response


def _get_kwargs(
    id: str,
    *,
    body: PatchTeamBody,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "patch",
        "url": "/teams/{id}".format(
            id=quote(str(id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Any | Error | PatchTeamResponse200 | None:
    if response.status_code == 200:
        response_200 = PatchTeamResponse200.from_dict(response.json())

        return response_200

    if response.status_code == 401:
        response_401 = Error.from_dict(response.json())

        return response_401

    if response.status_code == 402:
        response_402 = Error.from_dict(response.json())

        return response_402

    if response.status_code == 403:
        response_403 = Error.from_dict(response.json())

        return response_403

    if response.status_code == 404:
        response_404 = Error.from_dict(response.json())

        return response_404

    if response.status_code == 410:
        response_410 = Error.from_dict(response.json())

        return response_410

    if response.status_code == 422:
        response_422 = Error.from_dict(response.json())

        return response_422

    if response.status_code == 429:
        response_429 = cast(Any, None)
        return response_429

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[Any | Error | PatchTeamResponse200]:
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
    body: PatchTeamBody,
) -> Response[Any | Error | PatchTeamResponse200]:
    """Update a team

     A multi-purpose mutation endpoint: each body key selects an action, and several can be combined in
    one call (applied in the order below). The response is the team as the **last** applied action left
    it.

    Actions:

    | Body key | Effect |
    |---|---|
    | `make_admin` | Grant team-admin to a user id (or list of ids). |
    | `remove_admin` | Revoke team-admin. |
    | `remove_member` | Remove a user from the team and the team from the user. |
    | `delete_backtest` | Delete stored backtests (a `bkt_` id or a list) and unlink them from the team.
    |
    | `details` | Set the team's own fields: `name` (1 to 80 characters). |
    | `defaults` | The access every index of the team inherits (`index`), and whether backtest links
    open for anyone (`backtest.visibility`). Opening indices to others needs a plan with sharing. |
    | `factsheet_settings` | Team-wide factsheet branding and modules. |
    | `add_entity` / `remove_entity` | Add or remove a team this one shares with, by team id. |
    | `integration` / `remove_integration` | Switch a partner integration on, store its key, or remove
    it. |

    The caller must be an admin of the team (superadmins may act as any team). Plans are not changed
    here: `update_subscription` answers `410`; use the billing page.

    Args:
        id (str):
        body (PatchTeamBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | Error | PatchTeamResponse200]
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
    body: PatchTeamBody,
) -> Any | Error | PatchTeamResponse200 | None:
    """Update a team

     A multi-purpose mutation endpoint: each body key selects an action, and several can be combined in
    one call (applied in the order below). The response is the team as the **last** applied action left
    it.

    Actions:

    | Body key | Effect |
    |---|---|
    | `make_admin` | Grant team-admin to a user id (or list of ids). |
    | `remove_admin` | Revoke team-admin. |
    | `remove_member` | Remove a user from the team and the team from the user. |
    | `delete_backtest` | Delete stored backtests (a `bkt_` id or a list) and unlink them from the team.
    |
    | `details` | Set the team's own fields: `name` (1 to 80 characters). |
    | `defaults` | The access every index of the team inherits (`index`), and whether backtest links
    open for anyone (`backtest.visibility`). Opening indices to others needs a plan with sharing. |
    | `factsheet_settings` | Team-wide factsheet branding and modules. |
    | `add_entity` / `remove_entity` | Add or remove a team this one shares with, by team id. |
    | `integration` / `remove_integration` | Switch a partner integration on, store its key, or remove
    it. |

    The caller must be an admin of the team (superadmins may act as any team). Plans are not changed
    here: `update_subscription` answers `410`; use the billing page.

    Args:
        id (str):
        body (PatchTeamBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | Error | PatchTeamResponse200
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
    body: PatchTeamBody,
) -> Response[Any | Error | PatchTeamResponse200]:
    """Update a team

     A multi-purpose mutation endpoint: each body key selects an action, and several can be combined in
    one call (applied in the order below). The response is the team as the **last** applied action left
    it.

    Actions:

    | Body key | Effect |
    |---|---|
    | `make_admin` | Grant team-admin to a user id (or list of ids). |
    | `remove_admin` | Revoke team-admin. |
    | `remove_member` | Remove a user from the team and the team from the user. |
    | `delete_backtest` | Delete stored backtests (a `bkt_` id or a list) and unlink them from the team.
    |
    | `details` | Set the team's own fields: `name` (1 to 80 characters). |
    | `defaults` | The access every index of the team inherits (`index`), and whether backtest links
    open for anyone (`backtest.visibility`). Opening indices to others needs a plan with sharing. |
    | `factsheet_settings` | Team-wide factsheet branding and modules. |
    | `add_entity` / `remove_entity` | Add or remove a team this one shares with, by team id. |
    | `integration` / `remove_integration` | Switch a partner integration on, store its key, or remove
    it. |

    The caller must be an admin of the team (superadmins may act as any team). Plans are not changed
    here: `update_subscription` answers `410`; use the billing page.

    Args:
        id (str):
        body (PatchTeamBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | Error | PatchTeamResponse200]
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
    body: PatchTeamBody,
) -> Any | Error | PatchTeamResponse200 | None:
    """Update a team

     A multi-purpose mutation endpoint: each body key selects an action, and several can be combined in
    one call (applied in the order below). The response is the team as the **last** applied action left
    it.

    Actions:

    | Body key | Effect |
    |---|---|
    | `make_admin` | Grant team-admin to a user id (or list of ids). |
    | `remove_admin` | Revoke team-admin. |
    | `remove_member` | Remove a user from the team and the team from the user. |
    | `delete_backtest` | Delete stored backtests (a `bkt_` id or a list) and unlink them from the team.
    |
    | `details` | Set the team's own fields: `name` (1 to 80 characters). |
    | `defaults` | The access every index of the team inherits (`index`), and whether backtest links
    open for anyone (`backtest.visibility`). Opening indices to others needs a plan with sharing. |
    | `factsheet_settings` | Team-wide factsheet branding and modules. |
    | `add_entity` / `remove_entity` | Add or remove a team this one shares with, by team id. |
    | `integration` / `remove_integration` | Switch a partner integration on, store its key, or remove
    it. |

    The caller must be an admin of the team (superadmins may act as any team). Plans are not changed
    here: `update_subscription` answers `410`; use the billing page.

    Args:
        id (str):
        body (PatchTeamBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | Error | PatchTeamResponse200
    """

    return (
        await asyncio_detailed(
            id=id,
            client=client,
            body=body,
        )
    ).parsed
