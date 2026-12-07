from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.workflow import Workflow


T = TypeVar("T", bound="SimulateWorkflowBody")


@_attrs_define
class SimulateWorkflowBody:
    """
    Attributes:
        index_parameters (Workflow): An index definition: the `index_parameters` of `POST /simulate` and `POST
            /workflows`, and the record `GET /workflows/{workflow_id}` returns. The fields the platform sets (`id`,
            `team_id`, `stage`, `created_at`, `updated_at`, `backtest_id`, `failure_reason`) are ignored on input, so a
            fetched record can be sent back as it is.
        start_time (str | Unset): Overrides `index_parameters.start_time`.
        end_time (str | Unset): Overrides `index_parameters.end_time`.
        websocket_id (str | Unset): Also stream progress frames to this WebSocket connection. Also accepted as
            `connection_id`.
    """

    index_parameters: Workflow
    start_time: str | Unset = UNSET
    end_time: str | Unset = UNSET
    websocket_id: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        index_parameters = self.index_parameters.to_dict()

        start_time = self.start_time

        end_time = self.end_time

        websocket_id = self.websocket_id

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "index_parameters": index_parameters,
            }
        )
        if start_time is not UNSET:
            field_dict["start_time"] = start_time
        if end_time is not UNSET:
            field_dict["end_time"] = end_time
        if websocket_id is not UNSET:
            field_dict["websocket_id"] = websocket_id

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.workflow import Workflow

        d = dict(src_dict)
        index_parameters = Workflow.from_dict(d.pop("index_parameters"))

        start_time = d.pop("start_time", UNSET)

        end_time = d.pop("end_time", UNSET)

        websocket_id = d.pop("websocket_id", UNSET)

        simulate_workflow_body = cls(
            index_parameters=index_parameters,
            start_time=start_time,
            end_time=end_time,
            websocket_id=websocket_id,
        )

        simulate_workflow_body.additional_properties = d
        return simulate_workflow_body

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
