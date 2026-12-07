from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.workflow_visibility import WorkflowVisibility
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.operation import Operation
    from ..models.workflow_default_operations import WorkflowDefaultOperations


T = TypeVar("T", bound="Workflow")


@_attrs_define
class Workflow:
    """An index definition: the `index_parameters` of `POST /simulate` and `POST /workflows`, and the record `GET
    /workflows/{workflow_id}` returns. The fields the platform sets (`id`, `team_id`, `stage`, `created_at`,
    `updated_at`, `backtest_id`, `failure_reason`) are ignored on input, so a fetched record can be sent back as it is.

        Attributes:
            id (str | Unset): Workflow id, `idx_...`. Set by the platform.
            name (str | Unset):
            description (str | Unset):
            start_time (str | Unset): Start of the index history, `YYYY-MM-DD HH:MM:SS`.
            end_time (str | Unset): End of a backtest. Omit to run to today.
            start_value (float | Unset): Index level at `start_time`.
            exchange_calendar (str | Unset): Exchange calendar of the index's sessions. Example: XNYS.
            timezone (str | Unset):  Example: US/Eastern.
            eod_time (str | Unset): Local time of the end-of-day value. Example: 16:00:00.
            operations (list[Operation] | Unset): The operation graph. Every flow starts with a trigger and ends in
                `create_index_holdings`.
            default_operations (WorkflowDefaultOperations | Unset): Settings for the operations every index runs after its
                own, such as its value series (`create_index_value_eod_default`).
            visibility (WorkflowVisibility | Unset):
            team_id (str | Unset): Owning team. Set by the platform.
            stage (str | Unset): Set by the platform: `draft` (saved, never deployed), `pending` (deploying), `live`,
                `failed` (see `failure_reason`) or `stopped`.
            failure_reason (None | str | Unset): Why a deploy or a start failed.
            backtest_id (str | Unset): The backtest a deploy ran, `bkt_...`.
            created_at (str | Unset):
            updated_at (str | Unset):
    """

    id: str | Unset = UNSET
    name: str | Unset = UNSET
    description: str | Unset = UNSET
    start_time: str | Unset = UNSET
    end_time: str | Unset = UNSET
    start_value: float | Unset = UNSET
    exchange_calendar: str | Unset = UNSET
    timezone: str | Unset = UNSET
    eod_time: str | Unset = UNSET
    operations: list[Operation] | Unset = UNSET
    default_operations: WorkflowDefaultOperations | Unset = UNSET
    visibility: WorkflowVisibility | Unset = UNSET
    team_id: str | Unset = UNSET
    stage: str | Unset = UNSET
    failure_reason: None | str | Unset = UNSET
    backtest_id: str | Unset = UNSET
    created_at: str | Unset = UNSET
    updated_at: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        name = self.name

        description = self.description

        start_time = self.start_time

        end_time = self.end_time

        start_value = self.start_value

        exchange_calendar = self.exchange_calendar

        timezone = self.timezone

        eod_time = self.eod_time

        operations: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.operations, Unset):
            operations = []
            for operations_item_data in self.operations:
                operations_item = operations_item_data.to_dict()
                operations.append(operations_item)

        default_operations: dict[str, Any] | Unset = UNSET
        if not isinstance(self.default_operations, Unset):
            default_operations = self.default_operations.to_dict()

        visibility: str | Unset = UNSET
        if not isinstance(self.visibility, Unset):
            visibility = self.visibility.value

        team_id = self.team_id

        stage = self.stage

        failure_reason: None | str | Unset
        if isinstance(self.failure_reason, Unset):
            failure_reason = UNSET
        else:
            failure_reason = self.failure_reason

        backtest_id = self.backtest_id

        created_at = self.created_at

        updated_at = self.updated_at

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if id is not UNSET:
            field_dict["id"] = id
        if name is not UNSET:
            field_dict["name"] = name
        if description is not UNSET:
            field_dict["description"] = description
        if start_time is not UNSET:
            field_dict["start_time"] = start_time
        if end_time is not UNSET:
            field_dict["end_time"] = end_time
        if start_value is not UNSET:
            field_dict["start_value"] = start_value
        if exchange_calendar is not UNSET:
            field_dict["exchange_calendar"] = exchange_calendar
        if timezone is not UNSET:
            field_dict["timezone"] = timezone
        if eod_time is not UNSET:
            field_dict["eod_time"] = eod_time
        if operations is not UNSET:
            field_dict["operations"] = operations
        if default_operations is not UNSET:
            field_dict["default_operations"] = default_operations
        if visibility is not UNSET:
            field_dict["visibility"] = visibility
        if team_id is not UNSET:
            field_dict["team_id"] = team_id
        if stage is not UNSET:
            field_dict["stage"] = stage
        if failure_reason is not UNSET:
            field_dict["failure_reason"] = failure_reason
        if backtest_id is not UNSET:
            field_dict["backtest_id"] = backtest_id
        if created_at is not UNSET:
            field_dict["created_at"] = created_at
        if updated_at is not UNSET:
            field_dict["updated_at"] = updated_at

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.operation import Operation
        from ..models.workflow_default_operations import WorkflowDefaultOperations

        d = dict(src_dict)
        id = d.pop("id", UNSET)

        name = d.pop("name", UNSET)

        description = d.pop("description", UNSET)

        start_time = d.pop("start_time", UNSET)

        end_time = d.pop("end_time", UNSET)

        start_value = d.pop("start_value", UNSET)

        exchange_calendar = d.pop("exchange_calendar", UNSET)

        timezone = d.pop("timezone", UNSET)

        eod_time = d.pop("eod_time", UNSET)

        _operations = d.pop("operations", UNSET)
        operations: list[Operation] | Unset = UNSET
        if _operations is not UNSET:
            operations = []
            for operations_item_data in _operations:
                operations_item = Operation.from_dict(operations_item_data)

                operations.append(operations_item)

        _default_operations = d.pop("default_operations", UNSET)
        default_operations: WorkflowDefaultOperations | Unset
        if isinstance(_default_operations, Unset):
            default_operations = UNSET
        else:
            default_operations = WorkflowDefaultOperations.from_dict(
                _default_operations
            )

        _visibility = d.pop("visibility", UNSET)
        visibility: WorkflowVisibility | Unset
        if isinstance(_visibility, Unset):
            visibility = UNSET
        else:
            visibility = WorkflowVisibility(_visibility)

        team_id = d.pop("team_id", UNSET)

        stage = d.pop("stage", UNSET)

        def _parse_failure_reason(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        failure_reason = _parse_failure_reason(d.pop("failure_reason", UNSET))

        backtest_id = d.pop("backtest_id", UNSET)

        created_at = d.pop("created_at", UNSET)

        updated_at = d.pop("updated_at", UNSET)

        workflow = cls(
            id=id,
            name=name,
            description=description,
            start_time=start_time,
            end_time=end_time,
            start_value=start_value,
            exchange_calendar=exchange_calendar,
            timezone=timezone,
            eod_time=eod_time,
            operations=operations,
            default_operations=default_operations,
            visibility=visibility,
            team_id=team_id,
            stage=stage,
            failure_reason=failure_reason,
            backtest_id=backtest_id,
            created_at=created_at,
            updated_at=updated_at,
        )

        workflow.additional_properties = d
        return workflow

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
