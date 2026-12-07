from http import HTTPStatus
from typing import Any

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.sign_in_body import SignInBody
from ...models.sign_in_response_200 import SignInResponse200
from ...types import Response


def _get_kwargs(
    *,
    body: SignInBody,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/signin",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Error | SignInResponse200 | None:
    if response.status_code == 200:
        response_200 = SignInResponse200.from_dict(response.json())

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
        response_429 = Error.from_dict(response.json())

        return response_429

    if response.status_code == 502:
        response_502 = Error.from_dict(response.json())

        return response_502

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[Error | SignInResponse200]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: SignInBody,
) -> Response[Error | SignInResponse200]:
    """Sign in and get tokens

     Authenticates against Cognito using the `USER_PASSWORD_AUTH` flow and returns an id token, a refresh
    token and `primary_team`, the team the account acts as. Needs no credentials.

    Send `id_token` as the `Authorization` header on every authenticated request — **raw, with no
    `Bearer ` prefix**. It expires after `expires_in` seconds (3600 by default); use `POST
    /refresh_token` to get a new one without re-prompting for the password.

    Args:
        body (SignInBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | SignInResponse200]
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
    client: AuthenticatedClient | Client,
    body: SignInBody,
) -> Error | SignInResponse200 | None:
    """Sign in and get tokens

     Authenticates against Cognito using the `USER_PASSWORD_AUTH` flow and returns an id token, a refresh
    token and `primary_team`, the team the account acts as. Needs no credentials.

    Send `id_token` as the `Authorization` header on every authenticated request — **raw, with no
    `Bearer ` prefix**. It expires after `expires_in` seconds (3600 by default); use `POST
    /refresh_token` to get a new one without re-prompting for the password.

    Args:
        body (SignInBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | SignInResponse200
    """

    return sync_detailed(
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: SignInBody,
) -> Response[Error | SignInResponse200]:
    """Sign in and get tokens

     Authenticates against Cognito using the `USER_PASSWORD_AUTH` flow and returns an id token, a refresh
    token and `primary_team`, the team the account acts as. Needs no credentials.

    Send `id_token` as the `Authorization` header on every authenticated request — **raw, with no
    `Bearer ` prefix**. It expires after `expires_in` seconds (3600 by default); use `POST
    /refresh_token` to get a new one without re-prompting for the password.

    Args:
        body (SignInBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | SignInResponse200]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    body: SignInBody,
) -> Error | SignInResponse200 | None:
    """Sign in and get tokens

     Authenticates against Cognito using the `USER_PASSWORD_AUTH` flow and returns an id token, a refresh
    token and `primary_team`, the team the account acts as. Needs no credentials.

    Send `id_token` as the `Authorization` header on every authenticated request — **raw, with no
    `Bearer ` prefix**. It expires after `expires_in` seconds (3600 by default); use `POST
    /refresh_token` to get a new one without re-prompting for the password.

    Args:
        body (SignInBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | SignInResponse200
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
        )
    ).parsed
