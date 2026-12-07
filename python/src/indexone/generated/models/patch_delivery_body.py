from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.patch_delivery_body_stage import PatchDeliveryBodyStage
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.delivery_operation_node import DeliveryOperationNode


T = TypeVar("T", bound="PatchDeliveryBody")


@_attrs_define
class PatchDeliveryBody:
    """Any delivery field except `id`, `type`, `team_id` and `created_at`. `null` removes an attribute.

    Attributes:
        name (str | Unset):
        stage (PatchDeliveryBodyStage | Unset): Set to `draft` to pause the delivery.
        index_ids (list[str] | Unset):
        timezone (str | Unset):
        operations (list[DeliveryOperationNode] | Unset): Replaces the delivery's operations. Send the whole list — a
            partial list is stored as-is and is what will run.
    """

    name: str | Unset = UNSET
    stage: PatchDeliveryBodyStage | Unset = UNSET
    index_ids: list[str] | Unset = UNSET
    timezone: str | Unset = UNSET
    operations: list[DeliveryOperationNode] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        name = self.name

        stage: str | Unset = UNSET
        if not isinstance(self.stage, Unset):
            stage = self.stage.value

        index_ids: list[str] | Unset = UNSET
        if not isinstance(self.index_ids, Unset):
            index_ids = self.index_ids

        timezone = self.timezone

        operations: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.operations, Unset):
            operations = []
            for operations_item_data in self.operations:
                operations_item = operations_item_data.to_dict()
                operations.append(operations_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if name is not UNSET:
            field_dict["name"] = name
        if stage is not UNSET:
            field_dict["stage"] = stage
        if index_ids is not UNSET:
            field_dict["index_ids"] = index_ids
        if timezone is not UNSET:
            field_dict["timezone"] = timezone
        if operations is not UNSET:
            field_dict["operations"] = operations

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.delivery_operation_node import DeliveryOperationNode

        d = dict(src_dict)
        name = d.pop("name", UNSET)

        _stage = d.pop("stage", UNSET)
        stage: PatchDeliveryBodyStage | Unset
        if isinstance(_stage, Unset):
            stage = UNSET
        else:
            stage = PatchDeliveryBodyStage(_stage)

        index_ids = cast(list[str], d.pop("index_ids", UNSET))

        timezone = d.pop("timezone", UNSET)

        _operations = d.pop("operations", UNSET)
        operations: list[DeliveryOperationNode] | Unset = UNSET
        if _operations is not UNSET:
            operations = []
            for operations_item_data in _operations:
                operations_item = DeliveryOperationNode.from_dict(operations_item_data)

                operations.append(operations_item)

        patch_delivery_body = cls(
            name=name,
            stage=stage,
            index_ids=index_ids,
            timezone=timezone,
            operations=operations,
        )

        patch_delivery_body.additional_properties = d
        return patch_delivery_body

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
