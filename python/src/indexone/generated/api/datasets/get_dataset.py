from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.get_dataset_response_200 import GetDatasetResponse200
from ...types import UNSET, Response, Unset


def _get_kwargs(
    dataset_id: str,
    *,
    parsed: bool | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["parsed"] = parsed

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/dataset/{dataset_id}".format(
            dataset_id=quote(str(dataset_id), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Any | Error | GetDatasetResponse200 | None:
    if response.status_code == 200:
        response_200 = GetDatasetResponse200.from_dict(response.json())

        return response_200

    if response.status_code == 401:
        response_401 = Error.from_dict(response.json())

        return response_401

    if response.status_code == 403:
        response_403 = Error.from_dict(response.json())

        return response_403

    if response.status_code == 404:
        response_404 = cast(Any, None)
        return response_404

    if response.status_code == 429:
        response_429 = cast(Any, None)
        return response_429

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[Any | Error | GetDatasetResponse200]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    dataset_id: str,
    *,
    client: AuthenticatedClient,
    parsed: bool | Unset = UNSET,
) -> Response[Any | Error | GetDatasetResponse200]:
    """Get a dataset

     Returns the dataset record. With `parsed=true` the current parquet file is read from S3 and its rows
    are attached as `data` — convenient for previews, but it loads the whole dataset into the response,
    so avoid it for large files.

    Note there is no ownership check on this route: any authenticated caller who knows a `dst_...` id
    can read it.

    Args:
        dataset_id (str):
        parsed (bool | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | Error | GetDatasetResponse200]
    """

    kwargs = _get_kwargs(
        dataset_id=dataset_id,
        parsed=parsed,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    dataset_id: str,
    *,
    client: AuthenticatedClient,
    parsed: bool | Unset = UNSET,
) -> Any | Error | GetDatasetResponse200 | None:
    """Get a dataset

     Returns the dataset record. With `parsed=true` the current parquet file is read from S3 and its rows
    are attached as `data` — convenient for previews, but it loads the whole dataset into the response,
    so avoid it for large files.

    Note there is no ownership check on this route: any authenticated caller who knows a `dst_...` id
    can read it.

    Args:
        dataset_id (str):
        parsed (bool | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | Error | GetDatasetResponse200
    """

    return sync_detailed(
        dataset_id=dataset_id,
        client=client,
        parsed=parsed,
    ).parsed


async def asyncio_detailed(
    dataset_id: str,
    *,
    client: AuthenticatedClient,
    parsed: bool | Unset = UNSET,
) -> Response[Any | Error | GetDatasetResponse200]:
    """Get a dataset

     Returns the dataset record. With `parsed=true` the current parquet file is read from S3 and its rows
    are attached as `data` — convenient for previews, but it loads the whole dataset into the response,
    so avoid it for large files.

    Note there is no ownership check on this route: any authenticated caller who knows a `dst_...` id
    can read it.

    Args:
        dataset_id (str):
        parsed (bool | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | Error | GetDatasetResponse200]
    """

    kwargs = _get_kwargs(
        dataset_id=dataset_id,
        parsed=parsed,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    dataset_id: str,
    *,
    client: AuthenticatedClient,
    parsed: bool | Unset = UNSET,
) -> Any | Error | GetDatasetResponse200 | None:
    """Get a dataset

     Returns the dataset record. With `parsed=true` the current parquet file is read from S3 and its rows
    are attached as `data` — convenient for previews, but it loads the whole dataset into the response,
    so avoid it for large files.

    Note there is no ownership check on this route: any authenticated caller who knows a `dst_...` id
    can read it.

    Args:
        dataset_id (str):
        parsed (bool | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | Error | GetDatasetResponse200
    """

    return (
        await asyncio_detailed(
            dataset_id=dataset_id,
            client=client,
            parsed=parsed,
        )
    ).parsed
