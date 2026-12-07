from http import HTTPStatus
from typing import Any, cast

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.sign_up_body import SignUpBody
from ...models.sign_up_response_200_type_1 import SignUpResponse200Type1
from ...types import Response


def _get_kwargs(
    *,
    body: SignUpBody,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/signup",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Error | SignUpResponse200Type1 | str | None:
    if response.status_code == 200:

        def _parse_response_200(data: object) -> SignUpResponse200Type1 | str:
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                response_200_type_1 = SignUpResponse200Type1.from_dict(data)

                return response_200_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(SignUpResponse200Type1 | str, data)

        response_200 = _parse_response_200(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = Error.from_dict(response.json())

        return response_400

    if response.status_code == 409:
        response_409 = Error.from_dict(response.json())

        return response_409

    if response.status_code == 422:
        response_422 = Error.from_dict(response.json())

        return response_422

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
) -> Response[Error | SignUpResponse200Type1 | str]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: SignUpBody,
) -> Response[Error | SignUpResponse200Type1 | str]:
    """Create a user account

     Creates an account, unconfirmed, and emails a six-digit confirmation code to the address: call `POST
    /signup/confirm` with it next. Needs no credentials, so a script or an agent can sign up without the
    console; a person still has to read the code.

    The account cannot sign in, and has no team, until it is confirmed. Confirming joins the team that
    invited the address, or makes a new team with the account as its admin.

    The optional profile fields (`firstname`, `lastname`, `company`, `position`, `industry`, `use_case`,
    `country`, `company_type`, `heard_about`) are kept on the account.

    Without a `captcha_token`, a sign-up counts against its IP address's limit of 5 an hour. Disposable-
    email domains are refused.

    The same route doubles as the marketing contact form: `{"hubspot_only": true, ...}` records a
    contact and makes no account.

    Args:
        body (SignUpBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | SignUpResponse200Type1 | str]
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
    body: SignUpBody,
) -> Error | SignUpResponse200Type1 | str | None:
    """Create a user account

     Creates an account, unconfirmed, and emails a six-digit confirmation code to the address: call `POST
    /signup/confirm` with it next. Needs no credentials, so a script or an agent can sign up without the
    console; a person still has to read the code.

    The account cannot sign in, and has no team, until it is confirmed. Confirming joins the team that
    invited the address, or makes a new team with the account as its admin.

    The optional profile fields (`firstname`, `lastname`, `company`, `position`, `industry`, `use_case`,
    `country`, `company_type`, `heard_about`) are kept on the account.

    Without a `captcha_token`, a sign-up counts against its IP address's limit of 5 an hour. Disposable-
    email domains are refused.

    The same route doubles as the marketing contact form: `{"hubspot_only": true, ...}` records a
    contact and makes no account.

    Args:
        body (SignUpBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | SignUpResponse200Type1 | str
    """

    return sync_detailed(
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: SignUpBody,
) -> Response[Error | SignUpResponse200Type1 | str]:
    """Create a user account

     Creates an account, unconfirmed, and emails a six-digit confirmation code to the address: call `POST
    /signup/confirm` with it next. Needs no credentials, so a script or an agent can sign up without the
    console; a person still has to read the code.

    The account cannot sign in, and has no team, until it is confirmed. Confirming joins the team that
    invited the address, or makes a new team with the account as its admin.

    The optional profile fields (`firstname`, `lastname`, `company`, `position`, `industry`, `use_case`,
    `country`, `company_type`, `heard_about`) are kept on the account.

    Without a `captcha_token`, a sign-up counts against its IP address's limit of 5 an hour. Disposable-
    email domains are refused.

    The same route doubles as the marketing contact form: `{"hubspot_only": true, ...}` records a
    contact and makes no account.

    Args:
        body (SignUpBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | SignUpResponse200Type1 | str]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    body: SignUpBody,
) -> Error | SignUpResponse200Type1 | str | None:
    """Create a user account

     Creates an account, unconfirmed, and emails a six-digit confirmation code to the address: call `POST
    /signup/confirm` with it next. Needs no credentials, so a script or an agent can sign up without the
    console; a person still has to read the code.

    The account cannot sign in, and has no team, until it is confirmed. Confirming joins the team that
    invited the address, or makes a new team with the account as its admin.

    The optional profile fields (`firstname`, `lastname`, `company`, `position`, `industry`, `use_case`,
    `country`, `company_type`, `heard_about`) are kept on the account.

    Without a `captcha_token`, a sign-up counts against its IP address's limit of 5 an hour. Disposable-
    email domains are refused.

    The same route doubles as the marketing contact form: `{"hubspot_only": true, ...}` records a
    contact and makes no account.

    Args:
        body (SignUpBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | SignUpResponse200Type1 | str
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
        )
    ).parsed
