from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.team_billing_body import TeamBillingBody
from ...models.team_billing_response_200 import TeamBillingResponse200
from ...types import Response


def _get_kwargs(
    id: str,
    *,
    body: TeamBillingBody,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/teams/{id}/billing".format(
            id=quote(str(id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Error | TeamBillingResponse200 | None:
    if response.status_code == 200:
        response_200 = TeamBillingResponse200.from_dict(response.json())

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

    if response.status_code == 409:
        response_409 = Error.from_dict(response.json())

        return response_409

    if response.status_code == 422:
        response_422 = Error.from_dict(response.json())

        return response_422

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[Error | TeamBillingResponse200]:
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
    body: TeamBillingBody,
) -> Response[Error | TeamBillingResponse200]:
    """Subscribe, change or cancel a team's plan

     One endpoint for the team's plan; `action` says what to do.

    | `action` | Takes | Effect |
    |---|---|---|
    | `subscribe` | `plan`, `shared_payment_token` | An agent buys a monthly plan with a payment its
    owner approved. Without a token, the `402` says what to pay. See [Pay from an
    agent](/docs/agents/payments). |
    | `checkout` | `plan`, `interval` | Returns the `url` of a Stripe Checkout page where a person pays
    by card. |
    | `change_plan` | `plan`, `interval` | Moves a card-paid subscription to another plan. An upgrade is
    invoiced now. |
    | `cancel` | | The plan runs to the end of the period already paid for, then stops. |
    | `resume` | | Withdraws a pending cancellation. |
    | `portal` | | Returns the `url` of the Stripe page for cards and invoices. |

    A repeated `subscribe` with the same token and plan never charges twice. The caller must be an admin
    of the team.

    Args:
        id (str):
        body (TeamBillingBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | TeamBillingResponse200]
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
    body: TeamBillingBody,
) -> Error | TeamBillingResponse200 | None:
    """Subscribe, change or cancel a team's plan

     One endpoint for the team's plan; `action` says what to do.

    | `action` | Takes | Effect |
    |---|---|---|
    | `subscribe` | `plan`, `shared_payment_token` | An agent buys a monthly plan with a payment its
    owner approved. Without a token, the `402` says what to pay. See [Pay from an
    agent](/docs/agents/payments). |
    | `checkout` | `plan`, `interval` | Returns the `url` of a Stripe Checkout page where a person pays
    by card. |
    | `change_plan` | `plan`, `interval` | Moves a card-paid subscription to another plan. An upgrade is
    invoiced now. |
    | `cancel` | | The plan runs to the end of the period already paid for, then stops. |
    | `resume` | | Withdraws a pending cancellation. |
    | `portal` | | Returns the `url` of the Stripe page for cards and invoices. |

    A repeated `subscribe` with the same token and plan never charges twice. The caller must be an admin
    of the team.

    Args:
        id (str):
        body (TeamBillingBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | TeamBillingResponse200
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
    body: TeamBillingBody,
) -> Response[Error | TeamBillingResponse200]:
    """Subscribe, change or cancel a team's plan

     One endpoint for the team's plan; `action` says what to do.

    | `action` | Takes | Effect |
    |---|---|---|
    | `subscribe` | `plan`, `shared_payment_token` | An agent buys a monthly plan with a payment its
    owner approved. Without a token, the `402` says what to pay. See [Pay from an
    agent](/docs/agents/payments). |
    | `checkout` | `plan`, `interval` | Returns the `url` of a Stripe Checkout page where a person pays
    by card. |
    | `change_plan` | `plan`, `interval` | Moves a card-paid subscription to another plan. An upgrade is
    invoiced now. |
    | `cancel` | | The plan runs to the end of the period already paid for, then stops. |
    | `resume` | | Withdraws a pending cancellation. |
    | `portal` | | Returns the `url` of the Stripe page for cards and invoices. |

    A repeated `subscribe` with the same token and plan never charges twice. The caller must be an admin
    of the team.

    Args:
        id (str):
        body (TeamBillingBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | TeamBillingResponse200]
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
    body: TeamBillingBody,
) -> Error | TeamBillingResponse200 | None:
    """Subscribe, change or cancel a team's plan

     One endpoint for the team's plan; `action` says what to do.

    | `action` | Takes | Effect |
    |---|---|---|
    | `subscribe` | `plan`, `shared_payment_token` | An agent buys a monthly plan with a payment its
    owner approved. Without a token, the `402` says what to pay. See [Pay from an
    agent](/docs/agents/payments). |
    | `checkout` | `plan`, `interval` | Returns the `url` of a Stripe Checkout page where a person pays
    by card. |
    | `change_plan` | `plan`, `interval` | Moves a card-paid subscription to another plan. An upgrade is
    invoiced now. |
    | `cancel` | | The plan runs to the end of the period already paid for, then stops. |
    | `resume` | | Withdraws a pending cancellation. |
    | `portal` | | Returns the `url` of the Stripe page for cards and invoices. |

    A repeated `subscribe` with the same token and plan never charges twice. The caller must be an admin
    of the team.

    Args:
        id (str):
        body (TeamBillingBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | TeamBillingResponse200
    """

    return (
        await asyncio_detailed(
            id=id,
            client=client,
            body=body,
        )
    ).parsed
