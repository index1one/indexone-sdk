from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="CreateDatasetPresignedUrlBody")


@_attrs_define
class CreateDatasetPresignedUrlBody:
    """
    Attributes:
        file_type (str): MIME type of the upload; becomes the required `Content-Type` of the PUT. Example: text/csv.
        file_name (str | Unset): Optional filename. Defaults to a generated `fil_...` name.
    """

    file_type: str
    file_name: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        file_type = self.file_type

        file_name = self.file_name

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "file_type": file_type,
            }
        )
        if file_name is not UNSET:
            field_dict["file_name"] = file_name

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        file_type = d.pop("file_type")

        file_name = d.pop("file_name", UNSET)

        create_dataset_presigned_url_body = cls(
            file_type=file_type,
            file_name=file_name,
        )

        create_dataset_presigned_url_body.additional_properties = d
        return create_dataset_presigned_url_body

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
