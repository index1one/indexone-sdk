from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.get_operation_schema_response_200_operation_manifest import (
        GetOperationSchemaResponse200OperationManifest,
    )


T = TypeVar("T", bound="GetOperationSchemaResponse200")


@_attrs_define
class GetOperationSchemaResponse200:
    """
    Attributes:
        operation_manifest (GetOperationSchemaResponse200OperationManifest | Unset): Operation name to definition.
    """

    operation_manifest: GetOperationSchemaResponse200OperationManifest | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        operation_manifest: dict[str, Any] | Unset = UNSET
        if not isinstance(self.operation_manifest, Unset):
            operation_manifest = self.operation_manifest.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if operation_manifest is not UNSET:
            field_dict["operation_manifest"] = operation_manifest

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.get_operation_schema_response_200_operation_manifest import (
            GetOperationSchemaResponse200OperationManifest,
        )

        d = dict(src_dict)
        _operation_manifest = d.pop("operation_manifest", UNSET)
        operation_manifest: GetOperationSchemaResponse200OperationManifest | Unset
        if isinstance(_operation_manifest, Unset):
            operation_manifest = UNSET
        else:
            operation_manifest = (
                GetOperationSchemaResponse200OperationManifest.from_dict(
                    _operation_manifest
                )
            )

        get_operation_schema_response_200 = cls(
            operation_manifest=operation_manifest,
        )

        get_operation_schema_response_200.additional_properties = d
        return get_operation_schema_response_200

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
