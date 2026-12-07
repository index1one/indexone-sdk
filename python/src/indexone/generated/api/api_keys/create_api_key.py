from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.api_key import ApiKey
from ...models.error import Error
from ...types import Response


def _get_kwargs(
    id: str,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/teams/{id}/keys".format(
            id=quote(str(id), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> ApiKey | Error | None:
    if response.status_code == 200:
        response_200 = ApiKey.from_dict(response.json())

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

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[ApiKey | Error]:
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
) -> Response[ApiKey | Error]:
    """Create an API key

     Creates an API Gateway key for the team and attaches it to the usage plan that carries the rate
    limit. The plaintext key is in the `value` field of the response, and `GET /teams/{id}/keys` returns
    it again later, so it is not a show-once secret.

    This route needs only the id token, so an account made through the API can mint its team's first
    key. The caller must be a member of the team, and the plan caps how many keys a team holds.

    Args:
        id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ApiKey | Error]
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
) -> ApiKey | Error | None:
    """Create an API key

     Creates an API Gateway key for the team and attaches it to the usage plan that carries the rate
    limit. The plaintext key is in the `value` field of the response, and `GET /teams/{id}/keys` returns
    it again later, so it is not a show-once secret.

    This route needs only the id token, so an account made through the API can mint its team's first
    key. The caller must be a member of the team, and the plan caps how many keys a team holds.

    Args:
        id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ApiKey | Error
    """

    return sync_detailed(
        id=id,
        client=client,
    ).parsed


async def asyncio_detailed(
    id: str,
    *,
    client: AuthenticatedClient,
) -> Response[ApiKey | Error]:
    """Create an API key

     Creates an API Gateway key for the team and attaches it to the usage plan that carries the rate
    limit. The plaintext key is in the `value` field of the response, and `GET /teams/{id}/keys` returns
    it again later, so it is not a show-once secret.

    This route needs only the id token, so an account made through the API can mint its team's first
    key. The caller must be a member of the team, and the plan caps how many keys a team holds.

    Args:
        id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ApiKey | Error]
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
) -> ApiKey | Error | None:
    """Create an API key

     Creates an API Gateway key for the team and attaches it to the usage plan that carries the rate
    limit. The plaintext key is in the `value` field of the response, and `GET /teams/{id}/keys` returns
    it again later, so it is not a show-once secret.

    This route needs only the id token, so an account made through the API can mint its team's first
    key. The caller must be a member of the team, and the plan caps how many keys a team holds.

    Args:
        id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ApiKey | Error
    """

    return (
        await asyncio_detailed(
            id=id,
            client=client,
        )
    ).parsed
