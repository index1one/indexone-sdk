from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.get_operation_schema_response_200_operation_manifest_additional_property import (
        GetOperationSchemaResponse200OperationManifestAdditionalProperty,
    )


T = TypeVar("T", bound="GetOperationSchemaResponse200OperationManifest")


@_attrs_define
class GetOperationSchemaResponse200OperationManifest:
    """Operation name to definition."""

    additional_properties: dict[
        str, GetOperationSchemaResponse200OperationManifestAdditionalProperty
    ] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:

        field_dict: dict[str, Any] = {}
        for prop_name, prop in self.additional_properties.items():
            field_dict[prop_name] = prop.to_dict()

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.get_operation_schema_response_200_operation_manifest_additional_property import (
            GetOperationSchemaResponse200OperationManifestAdditionalProperty,
        )

        d = dict(src_dict)
        get_operation_schema_response_200_operation_manifest = cls()

        additional_properties = {}
        for prop_name, prop_dict in d.items():
            additional_property = GetOperationSchemaResponse200OperationManifestAdditionalProperty.from_dict(
                prop_dict
            )

            additional_properties[prop_name] = additional_property

        get_operation_schema_response_200_operation_manifest.additional_properties = (
            additional_properties
        )
        return get_operation_schema_response_200_operation_manifest

    @property
    def additional_keys(self) -> list[str]:
        return list(self.additional_properties.keys())

    def __getitem__(
        self, key: str
    ) -> GetOperationSchemaResponse200OperationManifestAdditionalProperty:
        return self.additional_properties[key]

    def __setitem__(
        self,
        key: str,
        value: GetOperationSchemaResponse200OperationManifestAdditionalProperty,
    ) -> None:
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties
