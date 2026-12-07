from http import HTTPStatus
from typing import Any

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.workflow import Workflow
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    team_id: str | Unset = UNSET,
    fields: str | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["team_id"] = team_id

    params["fields"] = fields

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/workflows",
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Error | list[Workflow] | None:
    if response.status_code == 200:
        response_200 = []
        _response_200 = response.json()
        for response_200_item_data in _response_200:
            response_200_item = Workflow.from_dict(response_200_item_data)

            response_200.append(response_200_item)

        return response_200

    if response.status_code == 401:
        response_401 = Error.from_dict(response.json())

        return response_401

    if response.status_code == 403:
        response_403 = Error.from_dict(response.json())

        return response_403

    if response.status_code == 404:
        response_404 = Error.from_dict(response.json())

        return response_404

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[Error | list[Workflow]]:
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
    fields: str | Unset = UNSET,
) -> Response[Error | list[Workflow]]:
    """List a team's workflows

     Lists the workflows a team owns.

    **A team API key alone is enough:** with no `Authorization` header it lists the key's own team. Send
    a sign-in token as well to list another team you belong to.

    Added 2026-07-21, replacing `GET /workflows/{id}`, where `{id}` confusingly meant a *team* id while
    the same path template under PATCH, DELETE and /executions meant a *workflow* id.

    Args:
        team_id (str | Unset):
        fields (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | list[Workflow]]
    """

    kwargs = _get_kwargs(
        team_id=team_id,
        fields=fields,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient,
    team_id: str | Unset = UNSET,
    fields: str | Unset = UNSET,
) -> Error | list[Workflow] | None:
    """List a team's workflows

     Lists the workflows a team owns.

    **A team API key alone is enough:** with no `Authorization` header it lists the key's own team. Send
    a sign-in token as well to list another team you belong to.

    Added 2026-07-21, replacing `GET /workflows/{id}`, where `{id}` confusingly meant a *team* id while
    the same path template under PATCH, DELETE and /executions meant a *workflow* id.

    Args:
        team_id (str | Unset):
        fields (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | list[Workflow]
    """

    return sync_detailed(
        client=client,
        team_id=team_id,
        fields=fields,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    team_id: str | Unset = UNSET,
    fields: str | Unset = UNSET,
) -> Response[Error | list[Workflow]]:
    """List a team's workflows

     Lists the workflows a team owns.

    **A team API key alone is enough:** with no `Authorization` header it lists the key's own team. Send
    a sign-in token as well to list another team you belong to.

    Added 2026-07-21, replacing `GET /workflows/{id}`, where `{id}` confusingly meant a *team* id while
    the same path template under PATCH, DELETE and /executions meant a *workflow* id.

    Args:
        team_id (str | Unset):
        fields (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | list[Workflow]]
    """

    kwargs = _get_kwargs(
        team_id=team_id,
        fields=fields,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
    team_id: str | Unset = UNSET,
    fields: str | Unset = UNSET,
) -> Error | list[Workflow] | None:
    """List a team's workflows

     Lists the workflows a team owns.

    **A team API key alone is enough:** with no `Authorization` header it lists the key's own team. Send
    a sign-in token as well to list another team you belong to.

    Added 2026-07-21, replacing `GET /workflows/{id}`, where `{id}` confusingly meant a *team* id while
    the same path template under PATCH, DELETE and /executions meant a *workflow* id.

    Args:
        team_id (str | Unset):
        fields (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | list[Workflow]
    """

    return (
        await asyncio_detailed(
            client=client,
            team_id=team_id,
            fields=fields,
        )
    ).parsed
