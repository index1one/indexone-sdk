from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.create_workflow_response_202_stage import CreateWorkflowResponse202Stage

T = TypeVar("T", bound="CreateWorkflowResponse202")


@_attrs_define
class CreateWorkflowResponse202:
    """
    Attributes:
        id (str):
        backtest_id (str):
        stage (CreateWorkflowResponse202Stage):
        created_at (str):
    """

    id: str
    backtest_id: str
    stage: CreateWorkflowResponse202Stage
    created_at: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        backtest_id = self.backtest_id

        stage = self.stage.value

        created_at = self.created_at

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "backtest_id": backtest_id,
                "stage": stage,
                "created_at": created_at,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        id = d.pop("id")

        backtest_id = d.pop("backtest_id")

        stage = CreateWorkflowResponse202Stage(d.pop("stage"))

        created_at = d.pop("created_at")

        create_workflow_response_202 = cls(
            id=id,
            backtest_id=backtest_id,
            stage=stage,
            created_at=created_at,
        )

        create_workflow_response_202.additional_properties = d
        return create_workflow_response_202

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
