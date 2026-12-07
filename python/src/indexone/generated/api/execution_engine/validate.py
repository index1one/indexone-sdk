from http import HTTPStatus
from typing import Any

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.validate_body import ValidateBody
from ...models.validate_response_200 import ValidateResponse200
from ...types import Response


def _get_kwargs(
    *,
    body: ValidateBody,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/validate",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Error | ValidateResponse200 | None:
    if response.status_code == 200:
        response_200 = ValidateResponse200.from_dict(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = Error.from_dict(response.json())

        return response_400

    if response.status_code == 401:
        response_401 = Error.from_dict(response.json())

        return response_401

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[Error | ValidateResponse200]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    body: ValidateBody,
) -> Response[Error | ValidateResponse200]:
    """Validate a workflow or a dataset without running it

     Two things can be validated, told apart by whether the body carries `dataset_id`.

    **Workflow** (no `dataset_id`) — checks the operation graph against the operation manifest: unknown
    operations, missing required parameters, broken `$ref` wiring, structural rules.

    **Dataset** (`dataset_id` present) — checks a dataset's data against its optional semantic-type
    schema. Pass `source` to check a file you have uploaded but not yet committed; omit it to report on
    the dataset as it stands. Reports unresolvable symbols (against the securities reference),
    unparseable dates, columns that differ from the stored data only by case, duplicate keys, out-of-
    range numbers and which dates are new — i.e. what will fire a `dataset_trigger`.

    **Advisory only.** This never blocks a commit and changes nothing; `ok: false` is information. Both
    shapes answer the same issues array (`severity`, `code`, `message`, `scope`). Column meanings come
    from the semantic type registry — `GET /schema` returns it as `semantic_manifest`.

    Args:
        body (ValidateBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ValidateResponse200]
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
    client: AuthenticatedClient,
    body: ValidateBody,
) -> Error | ValidateResponse200 | None:
    """Validate a workflow or a dataset without running it

     Two things can be validated, told apart by whether the body carries `dataset_id`.

    **Workflow** (no `dataset_id`) — checks the operation graph against the operation manifest: unknown
    operations, missing required parameters, broken `$ref` wiring, structural rules.

    **Dataset** (`dataset_id` present) — checks a dataset's data against its optional semantic-type
    schema. Pass `source` to check a file you have uploaded but not yet committed; omit it to report on
    the dataset as it stands. Reports unresolvable symbols (against the securities reference),
    unparseable dates, columns that differ from the stored data only by case, duplicate keys, out-of-
    range numbers and which dates are new — i.e. what will fire a `dataset_trigger`.

    **Advisory only.** This never blocks a commit and changes nothing; `ok: false` is information. Both
    shapes answer the same issues array (`severity`, `code`, `message`, `scope`). Column meanings come
    from the semantic type registry — `GET /schema` returns it as `semantic_manifest`.

    Args:
        body (ValidateBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ValidateResponse200
    """

    return sync_detailed(
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    body: ValidateBody,
) -> Response[Error | ValidateResponse200]:
    """Validate a workflow or a dataset without running it

     Two things can be validated, told apart by whether the body carries `dataset_id`.

    **Workflow** (no `dataset_id`) — checks the operation graph against the operation manifest: unknown
    operations, missing required parameters, broken `$ref` wiring, structural rules.

    **Dataset** (`dataset_id` present) — checks a dataset's data against its optional semantic-type
    schema. Pass `source` to check a file you have uploaded but not yet committed; omit it to report on
    the dataset as it stands. Reports unresolvable symbols (against the securities reference),
    unparseable dates, columns that differ from the stored data only by case, duplicate keys, out-of-
    range numbers and which dates are new — i.e. what will fire a `dataset_trigger`.

    **Advisory only.** This never blocks a commit and changes nothing; `ok: false` is information. Both
    shapes answer the same issues array (`severity`, `code`, `message`, `scope`). Column meanings come
    from the semantic type registry — `GET /schema` returns it as `semantic_manifest`.

    Args:
        body (ValidateBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ValidateResponse200]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
    body: ValidateBody,
) -> Error | ValidateResponse200 | None:
    """Validate a workflow or a dataset without running it

     Two things can be validated, told apart by whether the body carries `dataset_id`.

    **Workflow** (no `dataset_id`) — checks the operation graph against the operation manifest: unknown
    operations, missing required parameters, broken `$ref` wiring, structural rules.

    **Dataset** (`dataset_id` present) — checks a dataset's data against its optional semantic-type
    schema. Pass `source` to check a file you have uploaded but not yet committed; omit it to report on
    the dataset as it stands. Reports unresolvable symbols (against the securities reference),
    unparseable dates, columns that differ from the stored data only by case, duplicate keys, out-of-
    range numbers and which dates are new — i.e. what will fire a `dataset_trigger`.

    **Advisory only.** This never blocks a commit and changes nothing; `ok: false` is information. Both
    shapes answer the same issues array (`severity`, `code`, `message`, `scope`). Column meanings come
    from the semantic type registry — `GET /schema` returns it as `semantic_manifest`.

    Args:
        body (ValidateBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ValidateResponse200
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
        )
    ).parsed
