from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.get_backtest_response_200 import GetBacktestResponse200
from ...types import UNSET, Response, Unset


def _get_kwargs(
    backtest_id: str,
    *,
    include_series: bool | Unset = False,
    max_points: int | Unset = 500,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["include_series"] = include_series

    params["max_points"] = max_points

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/backtests/{backtest_id}".format(
            backtest_id=quote(str(backtest_id), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Any | Error | GetBacktestResponse200 | None:
    if response.status_code == 200:
        response_200 = GetBacktestResponse200.from_dict(response.json())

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
) -> Response[Any | Error | GetBacktestResponse200]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    backtest_id: str,
    *,
    client: AuthenticatedClient,
    include_series: bool | Unset = False,
    max_points: int | Unset = 500,
) -> Response[Any | Error | GetBacktestResponse200]:
    """Poll a backtest

     Fetch a persisted backtest by id: a performance summary (point and holdings counts, start/end value,
    cumulative return) and, with `?include_series=true`, the value series — evenly downsampled to
    `max_points` (default 500). When the backtest was run as part of a deploy, `deployed_index_id`
    carries the live index it produced. Waits server-side for the in-flight window, so polling straight
    after `POST /simulate` is fine. This is the REST twin of the MCP `get_backtest` tool — both call the
    same shared service.

    Args:
        backtest_id (str):
        include_series (bool | Unset):  Default: False.
        max_points (int | Unset):  Default: 500.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | Error | GetBacktestResponse200]
    """

    kwargs = _get_kwargs(
        backtest_id=backtest_id,
        include_series=include_series,
        max_points=max_points,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    backtest_id: str,
    *,
    client: AuthenticatedClient,
    include_series: bool | Unset = False,
    max_points: int | Unset = 500,
) -> Any | Error | GetBacktestResponse200 | None:
    """Poll a backtest

     Fetch a persisted backtest by id: a performance summary (point and holdings counts, start/end value,
    cumulative return) and, with `?include_series=true`, the value series — evenly downsampled to
    `max_points` (default 500). When the backtest was run as part of a deploy, `deployed_index_id`
    carries the live index it produced. Waits server-side for the in-flight window, so polling straight
    after `POST /simulate` is fine. This is the REST twin of the MCP `get_backtest` tool — both call the
    same shared service.

    Args:
        backtest_id (str):
        include_series (bool | Unset):  Default: False.
        max_points (int | Unset):  Default: 500.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | Error | GetBacktestResponse200
    """

    return sync_detailed(
        backtest_id=backtest_id,
        client=client,
        include_series=include_series,
        max_points=max_points,
    ).parsed


async def asyncio_detailed(
    backtest_id: str,
    *,
    client: AuthenticatedClient,
    include_series: bool | Unset = False,
    max_points: int | Unset = 500,
) -> Response[Any | Error | GetBacktestResponse200]:
    """Poll a backtest

     Fetch a persisted backtest by id: a performance summary (point and holdings counts, start/end value,
    cumulative return) and, with `?include_series=true`, the value series — evenly downsampled to
    `max_points` (default 500). When the backtest was run as part of a deploy, `deployed_index_id`
    carries the live index it produced. Waits server-side for the in-flight window, so polling straight
    after `POST /simulate` is fine. This is the REST twin of the MCP `get_backtest` tool — both call the
    same shared service.

    Args:
        backtest_id (str):
        include_series (bool | Unset):  Default: False.
        max_points (int | Unset):  Default: 500.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | Error | GetBacktestResponse200]
    """

    kwargs = _get_kwargs(
        backtest_id=backtest_id,
        include_series=include_series,
        max_points=max_points,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    backtest_id: str,
    *,
    client: AuthenticatedClient,
    include_series: bool | Unset = False,
    max_points: int | Unset = 500,
) -> Any | Error | GetBacktestResponse200 | None:
    """Poll a backtest

     Fetch a persisted backtest by id: a performance summary (point and holdings counts, start/end value,
    cumulative return) and, with `?include_series=true`, the value series — evenly downsampled to
    `max_points` (default 500). When the backtest was run as part of a deploy, `deployed_index_id`
    carries the live index it produced. Waits server-side for the in-flight window, so polling straight
    after `POST /simulate` is fine. This is the REST twin of the MCP `get_backtest` tool — both call the
    same shared service.

    Args:
        backtest_id (str):
        include_series (bool | Unset):  Default: False.
        max_points (int | Unset):  Default: 500.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | Error | GetBacktestResponse200
    """

    return (
        await asyncio_detailed(
            backtest_id=backtest_id,
            client=client,
            include_series=include_series,
            max_points=max_points,
        )
    ).parsed
