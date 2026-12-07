from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.patch_workflow_body_stage import PatchWorkflowBodyStage
from ..models.patch_workflow_body_visibility import PatchWorkflowBodyVisibility
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.patch_workflow_body_operations_item import (
        PatchWorkflowBodyOperationsItem,
    )


T = TypeVar("T", bound="PatchWorkflowBody")


@_attrs_define
class PatchWorkflowBody:
    """Any workflow field except `id`, `team_id`, `created_at` and `live_calc_start`, or `stage` on its own.

    Attributes:
        stage (PatchWorkflowBodyStage | Unset): On its own, stops or starts the index. Beside other fields it is
            dropped.
        name (str | Unset):
        description (str | Unset):
        visibility (PatchWorkflowBodyVisibility | Unset): `public` is readable by anyone and listed in the Index
            Directory; `unlisted` is readable by anyone with the link but not listed.
        operations (list[PatchWorkflowBodyOperationsItem] | Unset): The full operation DAG. Replaces the existing one
            wholesale.
        exchange_calendar (str | Unset):
        timezone (str | Unset):
    """

    stage: PatchWorkflowBodyStage | Unset = UNSET
    name: str | Unset = UNSET
    description: str | Unset = UNSET
    visibility: PatchWorkflowBodyVisibility | Unset = UNSET
    operations: list[PatchWorkflowBodyOperationsItem] | Unset = UNSET
    exchange_calendar: str | Unset = UNSET
    timezone: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        stage: str | Unset = UNSET
        if not isinstance(self.stage, Unset):
            stage = self.stage.value

        name = self.name

        description = self.description

        visibility: str | Unset = UNSET
        if not isinstance(self.visibility, Unset):
            visibility = self.visibility.value

        operations: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.operations, Unset):
            operations = []
            for operations_item_data in self.operations:
                operations_item = operations_item_data.to_dict()
                operations.append(operations_item)

        exchange_calendar = self.exchange_calendar

        timezone = self.timezone

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if stage is not UNSET:
            field_dict["stage"] = stage
        if name is not UNSET:
            field_dict["name"] = name
        if description is not UNSET:
            field_dict["description"] = description
        if visibility is not UNSET:
            field_dict["visibility"] = visibility
        if operations is not UNSET:
            field_dict["operations"] = operations
        if exchange_calendar is not UNSET:
            field_dict["exchange_calendar"] = exchange_calendar
        if timezone is not UNSET:
            field_dict["timezone"] = timezone

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.patch_workflow_body_operations_item import (
            PatchWorkflowBodyOperationsItem,
        )

        d = dict(src_dict)
        _stage = d.pop("stage", UNSET)
        stage: PatchWorkflowBodyStage | Unset
        if isinstance(_stage, Unset):
            stage = UNSET
        else:
            stage = PatchWorkflowBodyStage(_stage)

        name = d.pop("name", UNSET)

        description = d.pop("description", UNSET)

        _visibility = d.pop("visibility", UNSET)
        visibility: PatchWorkflowBodyVisibility | Unset
        if isinstance(_visibility, Unset):
            visibility = UNSET
        else:
            visibility = PatchWorkflowBodyVisibility(_visibility)

        _operations = d.pop("operations", UNSET)
        operations: list[PatchWorkflowBodyOperationsItem] | Unset = UNSET
        if _operations is not UNSET:
            operations = []
            for operations_item_data in _operations:
                operations_item = PatchWorkflowBodyOperationsItem.from_dict(
                    operations_item_data
                )

                operations.append(operations_item)

        exchange_calendar = d.pop("exchange_calendar", UNSET)

        timezone = d.pop("timezone", UNSET)

        patch_workflow_body = cls(
            stage=stage,
            name=name,
            description=description,
            visibility=visibility,
            operations=operations,
            exchange_calendar=exchange_calendar,
            timezone=timezone,
        )

        patch_workflow_body.additional_properties = d
        return patch_workflow_body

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
