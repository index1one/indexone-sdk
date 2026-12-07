from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.patch_dataset_body import PatchDatasetBody
from ...models.patch_dataset_response_200 import PatchDatasetResponse200
from ...types import Response


def _get_kwargs(
    dataset_id: str,
    *,
    body: PatchDatasetBody,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "patch",
        "url": "/dataset/{dataset_id}".format(
            dataset_id=quote(str(dataset_id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Any | Error | PatchDatasetResponse200 | None:
    if response.status_code == 200:
        response_200 = PatchDatasetResponse200.from_dict(response.json())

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
) -> Response[Any | Error | PatchDatasetResponse200]:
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
    body: PatchDatasetBody,
) -> Response[Any | Error | PatchDatasetResponse200]:
    """Update dataset metadata

     Updates a dataset's metadata. Only `name` and `description` may be changed; everything else on the
    record is an identifier or derived from one (`s3_url` and `url` embed the dataset id), so changing
    them would orphan the stored objects.

    The team record holds a full copy of each dataset, written once at creation. This endpoint rewrites
    that copy too, so a rename is reflected everywhere the team map is read. Data changes still go
    through `POST /dataset/{dataset_id}/mutation`.

    Added 2026-07-21.

    Args:
        dataset_id (str):
        body (PatchDatasetBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | Error | PatchDatasetResponse200]
    """

    kwargs = _get_kwargs(
        dataset_id=dataset_id,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    dataset_id: str,
    *,
    client: AuthenticatedClient,
    body: PatchDatasetBody,
) -> Any | Error | PatchDatasetResponse200 | None:
    """Update dataset metadata

     Updates a dataset's metadata. Only `name` and `description` may be changed; everything else on the
    record is an identifier or derived from one (`s3_url` and `url` embed the dataset id), so changing
    them would orphan the stored objects.

    The team record holds a full copy of each dataset, written once at creation. This endpoint rewrites
    that copy too, so a rename is reflected everywhere the team map is read. Data changes still go
    through `POST /dataset/{dataset_id}/mutation`.

    Added 2026-07-21.

    Args:
        dataset_id (str):
        body (PatchDatasetBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | Error | PatchDatasetResponse200
    """

    return sync_detailed(
        dataset_id=dataset_id,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    dataset_id: str,
    *,
    client: AuthenticatedClient,
    body: PatchDatasetBody,
) -> Response[Any | Error | PatchDatasetResponse200]:
    """Update dataset metadata

     Updates a dataset's metadata. Only `name` and `description` may be changed; everything else on the
    record is an identifier or derived from one (`s3_url` and `url` embed the dataset id), so changing
    them would orphan the stored objects.

    The team record holds a full copy of each dataset, written once at creation. This endpoint rewrites
    that copy too, so a rename is reflected everywhere the team map is read. Data changes still go
    through `POST /dataset/{dataset_id}/mutation`.

    Added 2026-07-21.

    Args:
        dataset_id (str):
        body (PatchDatasetBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | Error | PatchDatasetResponse200]
    """

    kwargs = _get_kwargs(
        dataset_id=dataset_id,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    dataset_id: str,
    *,
    client: AuthenticatedClient,
    body: PatchDatasetBody,
) -> Any | Error | PatchDatasetResponse200 | None:
    """Update dataset metadata

     Updates a dataset's metadata. Only `name` and `description` may be changed; everything else on the
    record is an identifier or derived from one (`s3_url` and `url` embed the dataset id), so changing
    them would orphan the stored objects.

    The team record holds a full copy of each dataset, written once at creation. This endpoint rewrites
    that copy too, so a rename is reflected everywhere the team map is read. Data changes still go
    through `POST /dataset/{dataset_id}/mutation`.

    Added 2026-07-21.

    Args:
        dataset_id (str):
        body (PatchDatasetBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | Error | PatchDatasetResponse200
    """

    return (
        await asyncio_detailed(
            dataset_id=dataset_id,
            client=client,
            body=body,
        )
    ).parsed
