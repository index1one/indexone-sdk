from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.simulate_workflow_response_200_status import (
    SimulateWorkflowResponse200Status,
)
from ..types import UNSET, Unset

T = TypeVar("T", bound="SimulateWorkflowResponse200")


@_attrs_define
class SimulateWorkflowResponse200:
    """
    Attributes:
        ok (bool):
        backtest_id (str):
        status (SimulateWorkflowResponse200Status):
        hint (str | Unset):
        connection_id (str | Unset):
    """

    ok: bool
    backtest_id: str
    status: SimulateWorkflowResponse200Status
    hint: str | Unset = UNSET
    connection_id: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        ok = self.ok

        backtest_id = self.backtest_id

        status = self.status.value

        hint = self.hint

        connection_id = self.connection_id

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "ok": ok,
                "backtest_id": backtest_id,
                "status": status,
            }
        )
        if hint is not UNSET:
            field_dict["hint"] = hint
        if connection_id is not UNSET:
            field_dict["connection_id"] = connection_id

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        ok = d.pop("ok")

        backtest_id = d.pop("backtest_id")

        status = SimulateWorkflowResponse200Status(d.pop("status"))

        hint = d.pop("hint", UNSET)

        connection_id = d.pop("connection_id", UNSET)

        simulate_workflow_response_200 = cls(
            ok=ok,
            backtest_id=backtest_id,
            status=status,
            hint=hint,
            connection_id=connection_id,
        )

        simulate_workflow_response_200.additional_properties = d
        return simulate_workflow_response_200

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
