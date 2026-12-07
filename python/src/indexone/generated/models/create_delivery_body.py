from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.create_delivery_body_stage import CreateDeliveryBodyStage
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.delivery_operation_node import DeliveryOperationNode


T = TypeVar("T", bound="CreateDeliveryBody")


@_attrs_define
class CreateDeliveryBody:
    """
    Attributes:
        team_id (str): Owning team. Must be a team the caller belongs to.
        name (str):
        operations (list[DeliveryOperationNode]): The delivery's operations, in execution order: `trigger -> index_panel
            -> send_<channel>` for a standard delivery, `trigger -> send_<partner>` for a partner one. Required.
        description (str | Unset):
        stage (CreateDeliveryBodyStage | Unset): `live` starts scheduling immediately. Default:
            CreateDeliveryBodyStage.LIVE.
        timezone (str | Unset):  Default: 'UTC'.
        index_id (str | Unset): Single target index. Use `index_ids` for several.
        index_ids (list[str] | Unset): Target indices. Both `idx_...` and legacy uuid ids are accepted.
    """

    team_id: str
    name: str
    operations: list[DeliveryOperationNode]
    description: str | Unset = UNSET
    stage: CreateDeliveryBodyStage | Unset = CreateDeliveryBodyStage.LIVE
    timezone: str | Unset = "UTC"
    index_id: str | Unset = UNSET
    index_ids: list[str] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        team_id = self.team_id

        name = self.name

        operations = []
        for operations_item_data in self.operations:
            operations_item = operations_item_data.to_dict()
            operations.append(operations_item)

        description = self.description

        stage: str | Unset = UNSET
        if not isinstance(self.stage, Unset):
            stage = self.stage.value

        timezone = self.timezone

        index_id = self.index_id

        index_ids: list[str] | Unset = UNSET
        if not isinstance(self.index_ids, Unset):
            index_ids = self.index_ids

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "team_id": team_id,
                "name": name,
                "operations": operations,
            }
        )
        if description is not UNSET:
            field_dict["description"] = description
        if stage is not UNSET:
            field_dict["stage"] = stage
        if timezone is not UNSET:
            field_dict["timezone"] = timezone
        if index_id is not UNSET:
            field_dict["index_id"] = index_id
        if index_ids is not UNSET:
            field_dict["index_ids"] = index_ids

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.delivery_operation_node import DeliveryOperationNode

        d = dict(src_dict)
        team_id = d.pop("team_id")

        name = d.pop("name")

        operations = []
        _operations = d.pop("operations")
        for operations_item_data in _operations:
            operations_item = DeliveryOperationNode.from_dict(operations_item_data)

            operations.append(operations_item)

        description = d.pop("description", UNSET)

        _stage = d.pop("stage", UNSET)
        stage: CreateDeliveryBodyStage | Unset
        if isinstance(_stage, Unset):
            stage = UNSET
        else:
            stage = CreateDeliveryBodyStage(_stage)

        timezone = d.pop("timezone", UNSET)

        index_id = d.pop("index_id", UNSET)

        index_ids = cast(list[str], d.pop("index_ids", UNSET))

        create_delivery_body = cls(
            team_id=team_id,
            name=name,
            operations=operations,
            description=description,
            stage=stage,
            timezone=timezone,
            index_id=index_id,
            index_ids=index_ids,
        )

        create_delivery_body.additional_properties = d
        return create_delivery_body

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
