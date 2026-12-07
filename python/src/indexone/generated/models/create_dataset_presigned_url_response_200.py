from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="CreateDatasetPresignedUrlResponse200")


@_attrs_define
class CreateDatasetPresignedUrlResponse200:
    """
    Attributes:
        url (str | Unset): Presigned PUT URL.
        key (str | Unset):
        bucket (str | Unset):
        dataset_id (str | Unset):
        content_type (str | Unset):
    """

    url: str | Unset = UNSET
    key: str | Unset = UNSET
    bucket: str | Unset = UNSET
    dataset_id: str | Unset = UNSET
    content_type: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        url = self.url

        key = self.key

        bucket = self.bucket

        dataset_id = self.dataset_id

        content_type = self.content_type

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if url is not UNSET:
            field_dict["url"] = url
        if key is not UNSET:
            field_dict["key"] = key
        if bucket is not UNSET:
            field_dict["bucket"] = bucket
        if dataset_id is not UNSET:
            field_dict["dataset_id"] = dataset_id
        if content_type is not UNSET:
            field_dict["content_type"] = content_type

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        url = d.pop("url", UNSET)

        key = d.pop("key", UNSET)

        bucket = d.pop("bucket", UNSET)

        dataset_id = d.pop("dataset_id", UNSET)

        content_type = d.pop("content_type", UNSET)

        create_dataset_presigned_url_response_200 = cls(
            url=url,
            key=key,
            bucket=bucket,
            dataset_id=dataset_id,
            content_type=content_type,
        )

        create_dataset_presigned_url_response_200.additional_properties = d
        return create_dataset_presigned_url_response_200

    @property
    def additional_keys(self) -> list[str]:
        return list(self.additional_properties.keys())

    def __getitem__(self, key: str) -> Any:
        return self.additional_properties[key]

    def __setitem__(self, key: str, value: Any) -> None:
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties
