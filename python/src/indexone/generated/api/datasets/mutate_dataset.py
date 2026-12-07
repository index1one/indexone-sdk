from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.mutate_dataset_body import MutateDatasetBody
from ...models.mutate_dataset_response_200 import MutateDatasetResponse200
from ...types import Response


def _get_kwargs(
    dataset_id: str,
    *,
    body: MutateDatasetBody,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/dataset/{dataset_id}/mutation".format(
            dataset_id=quote(str(dataset_id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Any | Error | MutateDatasetResponse200 | None:
    if response.status_code == 200:
        response_200 = MutateDatasetResponse200.from_dict(response.json())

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
) -> Response[Any | Error | MutateDatasetResponse200]:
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
    body: MutateDatasetBody,
) -> Response[Any | Error | MutateDatasetResponse200]:
    """Apply an upload to a dataset

     Step two of the upload flow. Reads the file you uploaded and folds it into the dataset's current
    parquet.

    - `append` — concatenate the new rows onto the existing data. Columns are unioned, so a schema
    mismatch produces nulls rather than an error.
    - `replace` — discard the existing data and use the upload as the new dataset.
    - `delete` — **deletes the entire dataset**: every S3 object under its prefix, the DynamoDB record
    and the team link. `mutation_data_url` is ignored. `DELETE /dataset/{dataset_id}` does exactly the
    same thing and says so in its name; prefer it.

    `mutation_data_url` is the presigned URL with its query string removed (or any `s3://` or
    `https://<bucket>.s3.amazonaws.com/<key>` URL). `.csv`, `.tsv` and `.parquet` are recognised by
    extension.

    On success a `dataset_update` trigger is posted so workflows consuming this dataset can react.

    Args:
        dataset_id (str):
        body (MutateDatasetBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | Error | MutateDatasetResponse200]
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
    body: MutateDatasetBody,
) -> Any | Error | MutateDatasetResponse200 | None:
    """Apply an upload to a dataset

     Step two of the upload flow. Reads the file you uploaded and folds it into the dataset's current
    parquet.

    - `append` — concatenate the new rows onto the existing data. Columns are unioned, so a schema
    mismatch produces nulls rather than an error.
    - `replace` — discard the existing data and use the upload as the new dataset.
    - `delete` — **deletes the entire dataset**: every S3 object under its prefix, the DynamoDB record
    and the team link. `mutation_data_url` is ignored. `DELETE /dataset/{dataset_id}` does exactly the
    same thing and says so in its name; prefer it.

    `mutation_data_url` is the presigned URL with its query string removed (or any `s3://` or
    `https://<bucket>.s3.amazonaws.com/<key>` URL). `.csv`, `.tsv` and `.parquet` are recognised by
    extension.

    On success a `dataset_update` trigger is posted so workflows consuming this dataset can react.

    Args:
        dataset_id (str):
        body (MutateDatasetBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | Error | MutateDatasetResponse200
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
    body: MutateDatasetBody,
) -> Response[Any | Error | MutateDatasetResponse200]:
    """Apply an upload to a dataset

     Step two of the upload flow. Reads the file you uploaded and folds it into the dataset's current
    parquet.

    - `append` — concatenate the new rows onto the existing data. Columns are unioned, so a schema
    mismatch produces nulls rather than an error.
    - `replace` — discard the existing data and use the upload as the new dataset.
    - `delete` — **deletes the entire dataset**: every S3 object under its prefix, the DynamoDB record
    and the team link. `mutation_data_url` is ignored. `DELETE /dataset/{dataset_id}` does exactly the
    same thing and says so in its name; prefer it.

    `mutation_data_url` is the presigned URL with its query string removed (or any `s3://` or
    `https://<bucket>.s3.amazonaws.com/<key>` URL). `.csv`, `.tsv` and `.parquet` are recognised by
    extension.

    On success a `dataset_update` trigger is posted so workflows consuming this dataset can react.

    Args:
        dataset_id (str):
        body (MutateDatasetBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | Error | MutateDatasetResponse200]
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
    body: MutateDatasetBody,
) -> Any | Error | MutateDatasetResponse200 | None:
    """Apply an upload to a dataset

     Step two of the upload flow. Reads the file you uploaded and folds it into the dataset's current
    parquet.

    - `append` — concatenate the new rows onto the existing data. Columns are unioned, so a schema
    mismatch produces nulls rather than an error.
    - `replace` — discard the existing data and use the upload as the new dataset.
    - `delete` — **deletes the entire dataset**: every S3 object under its prefix, the DynamoDB record
    and the team link. `mutation_data_url` is ignored. `DELETE /dataset/{dataset_id}` does exactly the
    same thing and says so in its name; prefer it.

    `mutation_data_url` is the presigned URL with its query string removed (or any `s3://` or
    `https://<bucket>.s3.amazonaws.com/<key>` URL). `.csv`, `.tsv` and `.parquet` are recognised by
    extension.

    On success a `dataset_update` trigger is posted so workflows consuming this dataset can react.

    Args:
        dataset_id (str):
        body (MutateDatasetBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | Error | MutateDatasetResponse200
    """

    return (
        await asyncio_detailed(
            dataset_id=dataset_id,
            client=client,
            body=body,
        )
    ).parsed
