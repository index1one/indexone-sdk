from http import HTTPStatus
from typing import Any

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.confirm_sign_up_body import ConfirmSignUpBody
from ...models.confirm_sign_up_response_200 import ConfirmSignUpResponse200
from ...models.error import Error
from ...types import Response


def _get_kwargs(
    *,
    body: ConfirmSignUpBody,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/signup/confirm",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> ConfirmSignUpResponse200 | Error | None:
    if response.status_code == 200:
        response_200 = ConfirmSignUpResponse200(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = Error.from_dict(response.json())

        return response_400

    if response.status_code == 404:
        response_404 = Error.from_dict(response.json())

        return response_404

    if response.status_code == 422:
        response_422 = Error.from_dict(response.json())

        return response_422

    if response.status_code == 429:
        response_429 = Error.from_dict(response.json())

        return response_429

    if response.status_code == 500:
        response_500 = Error.from_dict(response.json())

        return response_500

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[ConfirmSignUpResponse200 | Error]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: ConfirmSignUpBody,
) -> Response[ConfirmSignUpResponse200 | Error]:
    """Confirm a new account

     Confirms the address with the code `POST /signup` emailed, and sets the account up: it takes over
    the sandbox `claim` opens, or joins the team that invited the address (as an admin if the invite
    says so), or a new team is made with the account as its admin. After this the account can sign in.
    Confirming an account that is already confirmed also succeeds. Needs no credentials.

    Args:
        body (ConfirmSignUpBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ConfirmSignUpResponse200 | Error]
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
    body: ConfirmSignUpBody,
) -> ConfirmSignUpResponse200 | Error | None:
    """Confirm a new account

     Confirms the address with the code `POST /signup` emailed, and sets the account up: it takes over
    the sandbox `claim` opens, or joins the team that invited the address (as an admin if the invite
    says so), or a new team is made with the account as its admin. After this the account can sign in.
    Confirming an account that is already confirmed also succeeds. Needs no credentials.

    Args:
        body (ConfirmSignUpBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ConfirmSignUpResponse200 | Error
    """

    return sync_detailed(
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: ConfirmSignUpBody,
) -> Response[ConfirmSignUpResponse200 | Error]:
    """Confirm a new account

     Confirms the address with the code `POST /signup` emailed, and sets the account up: it takes over
    the sandbox `claim` opens, or joins the team that invited the address (as an admin if the invite
    says so), or a new team is made with the account as its admin. After this the account can sign in.
    Confirming an account that is already confirmed also succeeds. Needs no credentials.

    Args:
        body (ConfirmSignUpBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ConfirmSignUpResponse200 | Error]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    body: ConfirmSignUpBody,
) -> ConfirmSignUpResponse200 | Error | None:
    """Confirm a new account

     Confirms the address with the code `POST /signup` emailed, and sets the account up: it takes over
    the sandbox `claim` opens, or joins the team that invited the address (as an admin if the invite
    says so), or a new team is made with the account as its admin. After this the account can sign in.
    Confirming an account that is already confirmed also succeeds. Needs no credentials.

    Args:
        body (ConfirmSignUpBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ConfirmSignUpResponse200 | Error
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
        )
    ).parsed
