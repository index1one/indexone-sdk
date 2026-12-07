from http import HTTPStatus
from typing import Any, cast

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.query_response import QueryResponse
from ...models.query_table_order import QueryTableOrder
from ...models.query_table_table import QueryTableTable
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    table: QueryTableTable,
    pk: str,
    sk: str | Unset = UNSET,
    attributes: str | Unset = UNSET,
    order: QueryTableOrder | Unset = QueryTableOrder.ASCENDING,
    limit: int | Unset = UNSET,
    cursor: str | Unset = UNSET,
    map_symbols: bool | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    json_table = table.value
    params["table"] = json_table

    params["pk"] = pk

    params["sk"] = sk

    params["attributes"] = attributes

    json_order: str | Unset = UNSET
    if not isinstance(order, Unset):
        json_order = order.value

    params["order"] = json_order

    params["limit"] = limit

    params["cursor"] = cursor

    params["map_symbols"] = map_symbols

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/query",
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Any | Error | QueryResponse | None:
    if response.status_code == 200:
        response_200 = QueryResponse.from_dict(response.json())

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
        response_429 = cast(Any, None)
        return response_429

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[Any | Error | QueryResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    table: QueryTableTable,
    pk: str,
    sk: str | Unset = UNSET,
    attributes: str | Unset = UNSET,
    order: QueryTableOrder | Unset = QueryTableOrder.ASCENDING,
    limit: int | Unset = UNSET,
    cursor: str | Unset = UNSET,
    map_symbols: bool | Unset = UNSET,
) -> Response[Any | Error | QueryResponse]:
    """Query workflow-plane data

     The main data-read path for `idx_...` indices. It exposes the underlying DynamoDB tables directly as
    a keyed query: you pick a table, give a partition key (`pk` — the workflow or delivery id) and get
    back rows in sort-key order.

    **Tables** (`table`): `index-parameters` (the workflow definition itself, no sort key), `index-
    holdings`, `index-values-eod`, `index-weightings`, `index-universes`, `index-corporate-actions` (all
    sorted by `time`), and `deliveries` (no sort key).

    **Narrowing the read.** `sk` pins one exact sort-key value — the fastest way to fetch a single
    snapshot. `attributes` is a projection: only the named top-level fields come back, which matters
    because holdings and universe rows are large. `order=descending` with `limit` is the idiom for "most
    recent N".

    **Paging.** `cursor` is an opaque base64-encoded DynamoDB `LastEvaluatedKey`; never parse or
    construct it. It is returned only when `limit` was reached and more rows exist. Without `limit` the
    handler pages internally and returns the whole partition in one response — safe for values,
    expensive for holdings.

    **Symbols.** `map_symbols=true` adds a `figi_symbols` map covering every identifier that appears
    anywhere in the payload, so you can render tickers without a second lookup.

    **Access control.** `pk` must be a workflow or delivery id belonging to one of the caller's teams
    (site admins bypass this). This is the only authorization check — there is no per-table permission.

    Args:
        table (QueryTableTable):
        pk (str):
        sk (str | Unset):
        attributes (str | Unset):
        order (QueryTableOrder | Unset):  Default: QueryTableOrder.ASCENDING.
        limit (int | Unset):
        cursor (str | Unset):
        map_symbols (bool | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | Error | QueryResponse]
    """

    kwargs = _get_kwargs(
        table=table,
        pk=pk,
        sk=sk,
        attributes=attributes,
        order=order,
        limit=limit,
        cursor=cursor,
        map_symbols=map_symbols,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient,
    table: QueryTableTable,
    pk: str,
    sk: str | Unset = UNSET,
    attributes: str | Unset = UNSET,
    order: QueryTableOrder | Unset = QueryTableOrder.ASCENDING,
    limit: int | Unset = UNSET,
    cursor: str | Unset = UNSET,
    map_symbols: bool | Unset = UNSET,
) -> Any | Error | QueryResponse | None:
    """Query workflow-plane data

     The main data-read path for `idx_...` indices. It exposes the underlying DynamoDB tables directly as
    a keyed query: you pick a table, give a partition key (`pk` — the workflow or delivery id) and get
    back rows in sort-key order.

    **Tables** (`table`): `index-parameters` (the workflow definition itself, no sort key), `index-
    holdings`, `index-values-eod`, `index-weightings`, `index-universes`, `index-corporate-actions` (all
    sorted by `time`), and `deliveries` (no sort key).

    **Narrowing the read.** `sk` pins one exact sort-key value — the fastest way to fetch a single
    snapshot. `attributes` is a projection: only the named top-level fields come back, which matters
    because holdings and universe rows are large. `order=descending` with `limit` is the idiom for "most
    recent N".

    **Paging.** `cursor` is an opaque base64-encoded DynamoDB `LastEvaluatedKey`; never parse or
    construct it. It is returned only when `limit` was reached and more rows exist. Without `limit` the
    handler pages internally and returns the whole partition in one response — safe for values,
    expensive for holdings.

    **Symbols.** `map_symbols=true` adds a `figi_symbols` map covering every identifier that appears
    anywhere in the payload, so you can render tickers without a second lookup.

    **Access control.** `pk` must be a workflow or delivery id belonging to one of the caller's teams
    (site admins bypass this). This is the only authorization check — there is no per-table permission.

    Args:
        table (QueryTableTable):
        pk (str):
        sk (str | Unset):
        attributes (str | Unset):
        order (QueryTableOrder | Unset):  Default: QueryTableOrder.ASCENDING.
        limit (int | Unset):
        cursor (str | Unset):
        map_symbols (bool | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | Error | QueryResponse
    """

    return sync_detailed(
        client=client,
        table=table,
        pk=pk,
        sk=sk,
        attributes=attributes,
        order=order,
        limit=limit,
        cursor=cursor,
        map_symbols=map_symbols,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    table: QueryTableTable,
    pk: str,
    sk: str | Unset = UNSET,
    attributes: str | Unset = UNSET,
    order: QueryTableOrder | Unset = QueryTableOrder.ASCENDING,
    limit: int | Unset = UNSET,
    cursor: str | Unset = UNSET,
    map_symbols: bool | Unset = UNSET,
) -> Response[Any | Error | QueryResponse]:
    """Query workflow-plane data

     The main data-read path for `idx_...` indices. It exposes the underlying DynamoDB tables directly as
    a keyed query: you pick a table, give a partition key (`pk` — the workflow or delivery id) and get
    back rows in sort-key order.

    **Tables** (`table`): `index-parameters` (the workflow definition itself, no sort key), `index-
    holdings`, `index-values-eod`, `index-weightings`, `index-universes`, `index-corporate-actions` (all
    sorted by `time`), and `deliveries` (no sort key).

    **Narrowing the read.** `sk` pins one exact sort-key value — the fastest way to fetch a single
    snapshot. `attributes` is a projection: only the named top-level fields come back, which matters
    because holdings and universe rows are large. `order=descending` with `limit` is the idiom for "most
    recent N".

    **Paging.** `cursor` is an opaque base64-encoded DynamoDB `LastEvaluatedKey`; never parse or
    construct it. It is returned only when `limit` was reached and more rows exist. Without `limit` the
    handler pages internally and returns the whole partition in one response — safe for values,
    expensive for holdings.

    **Symbols.** `map_symbols=true` adds a `figi_symbols` map covering every identifier that appears
    anywhere in the payload, so you can render tickers without a second lookup.

    **Access control.** `pk` must be a workflow or delivery id belonging to one of the caller's teams
    (site admins bypass this). This is the only authorization check — there is no per-table permission.

    Args:
        table (QueryTableTable):
        pk (str):
        sk (str | Unset):
        attributes (str | Unset):
        order (QueryTableOrder | Unset):  Default: QueryTableOrder.ASCENDING.
        limit (int | Unset):
        cursor (str | Unset):
        map_symbols (bool | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | Error | QueryResponse]
    """

    kwargs = _get_kwargs(
        table=table,
        pk=pk,
        sk=sk,
        attributes=attributes,
        order=order,
        limit=limit,
        cursor=cursor,
        map_symbols=map_symbols,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
    table: QueryTableTable,
    pk: str,
    sk: str | Unset = UNSET,
    attributes: str | Unset = UNSET,
    order: QueryTableOrder | Unset = QueryTableOrder.ASCENDING,
    limit: int | Unset = UNSET,
    cursor: str | Unset = UNSET,
    map_symbols: bool | Unset = UNSET,
) -> Any | Error | QueryResponse | None:
    """Query workflow-plane data

     The main data-read path for `idx_...` indices. It exposes the underlying DynamoDB tables directly as
    a keyed query: you pick a table, give a partition key (`pk` — the workflow or delivery id) and get
    back rows in sort-key order.

    **Tables** (`table`): `index-parameters` (the workflow definition itself, no sort key), `index-
    holdings`, `index-values-eod`, `index-weightings`, `index-universes`, `index-corporate-actions` (all
    sorted by `time`), and `deliveries` (no sort key).

    **Narrowing the read.** `sk` pins one exact sort-key value — the fastest way to fetch a single
    snapshot. `attributes` is a projection: only the named top-level fields come back, which matters
    because holdings and universe rows are large. `order=descending` with `limit` is the idiom for "most
    recent N".

    **Paging.** `cursor` is an opaque base64-encoded DynamoDB `LastEvaluatedKey`; never parse or
    construct it. It is returned only when `limit` was reached and more rows exist. Without `limit` the
    handler pages internally and returns the whole partition in one response — safe for values,
    expensive for holdings.

    **Symbols.** `map_symbols=true` adds a `figi_symbols` map covering every identifier that appears
    anywhere in the payload, so you can render tickers without a second lookup.

    **Access control.** `pk` must be a workflow or delivery id belonging to one of the caller's teams
    (site admins bypass this). This is the only authorization check — there is no per-table permission.

    Args:
        table (QueryTableTable):
        pk (str):
        sk (str | Unset):
        attributes (str | Unset):
        order (QueryTableOrder | Unset):  Default: QueryTableOrder.ASCENDING.
        limit (int | Unset):
        cursor (str | Unset):
        map_symbols (bool | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | Error | QueryResponse
    """

    return (
        await asyncio_detailed(
            client=client,
            table=table,
            pk=pk,
            sk=sk,
            attributes=attributes,
            order=order,
            limit=limit,
            cursor=cursor,
            map_symbols=map_symbols,
        )
    ).parsed
