from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.execute_operations_body_operations_item import (
        ExecuteOperationsBodyOperationsItem,
    )


T = TypeVar("T", bound="ExecuteOperationsBody")


@_attrs_define
class ExecuteOperationsBody:
    """
    Attributes:
        operations (list[ExecuteOperationsBodyOperationsItem] | Unset): The DAG to run.
        websocket_id (str | Unset): WebSocket connection id to stream node results to. Also accepted as `connection_id`.
        team_id (str | Unset):
    """

    operations: list[ExecuteOperationsBodyOperationsItem] | Unset = UNSET
    websocket_id: str | Unset = UNSET
    team_id: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        operations: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.operations, Unset):
            operations = []
            for operations_item_data in self.operations:
                operations_item = operations_item_data.to_dict()
                operations.append(operations_item)

        websocket_id = self.websocket_id

        team_id = self.team_id

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if operations is not UNSET:
            field_dict["operations"] = operations
        if websocket_id is not UNSET:
            field_dict["websocket_id"] = websocket_id
        if team_id is not UNSET:
            field_dict["team_id"] = team_id

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.execute_operations_body_operations_item import (
            ExecuteOperationsBodyOperationsItem,
        )

        d = dict(src_dict)
        _operations = d.pop("operations", UNSET)
        operations: list[ExecuteOperationsBodyOperationsItem] | Unset = UNSET
        if _operations is not UNSET:
            operations = []
            for operations_item_data in _operations:
                operations_item = ExecuteOperationsBodyOperationsItem.from_dict(
                    operations_item_data
                )

                operations.append(operations_item)

        websocket_id = d.pop("websocket_id", UNSET)

        team_id = d.pop("team_id", UNSET)

        execute_operations_body = cls(
            operations=operations,
            websocket_id=websocket_id,
            team_id=team_id,
        )

        execute_operations_body.additional_properties = d
        return execute_operations_body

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
