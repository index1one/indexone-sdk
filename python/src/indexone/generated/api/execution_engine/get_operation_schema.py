from http import HTTPStatus
from typing import Any

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.get_operation_schema_response_200 import GetOperationSchemaResponse200
from ...types import Response


def _get_kwargs() -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/schema",
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Error | GetOperationSchemaResponse200 | None:
    if response.status_code == 200:
        response_200 = GetOperationSchemaResponse200.from_dict(response.json())

        return response_200

    if response.status_code == 500:
        response_500 = Error.from_dict(response.json())

        return response_500

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[Error | GetOperationSchemaResponse200]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
) -> Response[Error | GetOperationSchemaResponse200]:
    """Get the operation catalog

     Returns the live operation catalog: every operation the execution engine can run, with its parameter
    schema, input and output contracts, and documentation. The operations cover triggers, core data (EOD
    prices, fundamentals, FX, corporate actions, quotes), dataset loading, transformation, statistics,
    optimisation, index construction, storage and delivery.

    This is the authoritative source when building a DAG — operation names, parameter names and enum
    values must come from here, not from memory, because the catalog changes as operations are added.

    The response is `{"operation_manifest": {<name>: {...}}}`. It is a few hundred KB. **This route is
    unauthenticated** and takes no parameters.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | GetOperationSchemaResponse200]
    """

    kwargs = _get_kwargs()

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
) -> Error | GetOperationSchemaResponse200 | None:
    """Get the operation catalog

     Returns the live operation catalog: every operation the execution engine can run, with its parameter
    schema, input and output contracts, and documentation. The operations cover triggers, core data (EOD
    prices, fundamentals, FX, corporate actions, quotes), dataset loading, transformation, statistics,
    optimisation, index construction, storage and delivery.

    This is the authoritative source when building a DAG — operation names, parameter names and enum
    values must come from here, not from memory, because the catalog changes as operations are added.

    The response is `{"operation_manifest": {<name>: {...}}}`. It is a few hundred KB. **This route is
    unauthenticated** and takes no parameters.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | GetOperationSchemaResponse200
    """

    return sync_detailed(
        client=client,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
) -> Response[Error | GetOperationSchemaResponse200]:
    """Get the operation catalog

     Returns the live operation catalog: every operation the execution engine can run, with its parameter
    schema, input and output contracts, and documentation. The operations cover triggers, core data (EOD
    prices, fundamentals, FX, corporate actions, quotes), dataset loading, transformation, statistics,
    optimisation, index construction, storage and delivery.

    This is the authoritative source when building a DAG — operation names, parameter names and enum
    values must come from here, not from memory, because the catalog changes as operations are added.

    The response is `{"operation_manifest": {<name>: {...}}}`. It is a few hundred KB. **This route is
    unauthenticated** and takes no parameters.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | GetOperationSchemaResponse200]
    """

    kwargs = _get_kwargs()

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
) -> Error | GetOperationSchemaResponse200 | None:
    """Get the operation catalog

     Returns the live operation catalog: every operation the execution engine can run, with its parameter
    schema, input and output contracts, and documentation. The operations cover triggers, core data (EOD
    prices, fundamentals, FX, corporate actions, quotes), dataset loading, transformation, statistics,
    optimisation, index construction, storage and delivery.

    This is the authoritative source when building a DAG — operation names, parameter names and enum
    values must come from here, not from memory, because the catalog changes as operations are added.

    The response is `{"operation_manifest": {<name>: {...}}}`. It is a few hundred KB. **This route is
    unauthenticated** and takes no parameters.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | GetOperationSchemaResponse200
    """

    return (
        await asyncio_detailed(
            client=client,
        )
    ).parsed
