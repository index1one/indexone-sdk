from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.delete_dataset_response_200 import DeleteDatasetResponse200
from ...models.error import Error
from ...types import Response


def _get_kwargs(
    dataset_id: str,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "delete",
        "url": "/dataset/{dataset_id}".format(
            dataset_id=quote(str(dataset_id), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Any | DeleteDatasetResponse200 | Error | None:
    if response.status_code == 200:
        response_200 = DeleteDatasetResponse200.from_dict(response.json())

        return response_200

    if response.status_code == 401:
        response_401 = Error.from_dict(response.json())

        return response_401

    if response.status_code == 403:
        response_403 = cast(Any, None)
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
) -> Response[Any | DeleteDatasetResponse200 | Error]:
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
) -> Response[Any | DeleteDatasetResponse200 | Error]:
    """Delete a dataset

     Deletes a dataset: its record and its entry in the team's `datasets` map, so nothing can load it
    again. Not reversible.

    Added 2026-07-21. The same delete remains available as `POST /dataset/{dataset_id}/mutation` with
    `{"mutation": "delete"}`, which is how deletion worked before this route existed — an overload that
    made a destructive action look like a data append. Prefer `DELETE`.

    Workflows referencing the dataset are not updated and will fail on their next run.

    Args:
        dataset_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | DeleteDatasetResponse200 | Error]
    """

    kwargs = _get_kwargs(
        dataset_id=dataset_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    dataset_id: str,
    *,
    client: AuthenticatedClient,
) -> Any | DeleteDatasetResponse200 | Error | None:
    """Delete a dataset

     Deletes a dataset: its record and its entry in the team's `datasets` map, so nothing can load it
    again. Not reversible.

    Added 2026-07-21. The same delete remains available as `POST /dataset/{dataset_id}/mutation` with
    `{"mutation": "delete"}`, which is how deletion worked before this route existed — an overload that
    made a destructive action look like a data append. Prefer `DELETE`.

    Workflows referencing the dataset are not updated and will fail on their next run.

    Args:
        dataset_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | DeleteDatasetResponse200 | Error
    """

    return sync_detailed(
        dataset_id=dataset_id,
        client=client,
    ).parsed


async def asyncio_detailed(
    dataset_id: str,
    *,
    client: AuthenticatedClient,
) -> Response[Any | DeleteDatasetResponse200 | Error]:
    """Delete a dataset

     Deletes a dataset: its record and its entry in the team's `datasets` map, so nothing can load it
    again. Not reversible.

    Added 2026-07-21. The same delete remains available as `POST /dataset/{dataset_id}/mutation` with
    `{"mutation": "delete"}`, which is how deletion worked before this route existed — an overload that
    made a destructive action look like a data append. Prefer `DELETE`.

    Workflows referencing the dataset are not updated and will fail on their next run.

    Args:
        dataset_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | DeleteDatasetResponse200 | Error]
    """

    kwargs = _get_kwargs(
        dataset_id=dataset_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    dataset_id: str,
    *,
    client: AuthenticatedClient,
) -> Any | DeleteDatasetResponse200 | Error | None:
    """Delete a dataset

     Deletes a dataset: its record and its entry in the team's `datasets` map, so nothing can load it
    again. Not reversible.

    Added 2026-07-21. The same delete remains available as `POST /dataset/{dataset_id}/mutation` with
    `{"mutation": "delete"}`, which is how deletion worked before this route existed — an overload that
    made a destructive action look like a data append. Prefer `DELETE`.

    Workflows referencing the dataset are not updated and will fail on their next run.

    Args:
        dataset_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | DeleteDatasetResponse200 | Error
    """

    return (
        await asyncio_detailed(
            dataset_id=dataset_id,
            client=client,
        )
    ).parsed
