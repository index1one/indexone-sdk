from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.get_backtest_response_200_status import GetBacktestResponse200Status
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.get_backtest_response_200_end import GetBacktestResponse200End
    from ..models.get_backtest_response_200_start import GetBacktestResponse200Start
    from ..models.index_value import IndexValue


T = TypeVar("T", bound="GetBacktestResponse200")


@_attrs_define
class GetBacktestResponse200:
    """
    Attributes:
        ok (bool | Unset):
        status (GetBacktestResponse200Status | Unset):
        backtest_id (str | Unset):
        created_at (str | Unset):
        name (None | str | Unset):
        values_count (int | Unset):
        holdings_events (int | None | Unset):
        start (GetBacktestResponse200Start | Unset):
        end (GetBacktestResponse200End | Unset):
        cumulative_return (float | Unset):
        values (list[IndexValue] | Unset): Present only with `include_series=true`.
        values_downsampled (bool | Unset):
        deployed_index_id (None | str | Unset):
        error (None | str | Unset):
        hint (str | Unset):
    """

    ok: bool | Unset = UNSET
    status: GetBacktestResponse200Status | Unset = UNSET
    backtest_id: str | Unset = UNSET
    created_at: str | Unset = UNSET
    name: None | str | Unset = UNSET
    values_count: int | Unset = UNSET
    holdings_events: int | None | Unset = UNSET
    start: GetBacktestResponse200Start | Unset = UNSET
    end: GetBacktestResponse200End | Unset = UNSET
    cumulative_return: float | Unset = UNSET
    values: list[IndexValue] | Unset = UNSET
    values_downsampled: bool | Unset = UNSET
    deployed_index_id: None | str | Unset = UNSET
    error: None | str | Unset = UNSET
    hint: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        ok = self.ok

        status: str | Unset = UNSET
        if not isinstance(self.status, Unset):
            status = self.status.value

        backtest_id = self.backtest_id

        created_at = self.created_at

        name: None | str | Unset
        if isinstance(self.name, Unset):
            name = UNSET
        else:
            name = self.name

        values_count = self.values_count

        holdings_events: int | None | Unset
        if isinstance(self.holdings_events, Unset):
            holdings_events = UNSET
        else:
            holdings_events = self.holdings_events

        start: dict[str, Any] | Unset = UNSET
        if not isinstance(self.start, Unset):
            start = self.start.to_dict()

        end: dict[str, Any] | Unset = UNSET
        if not isinstance(self.end, Unset):
            end = self.end.to_dict()

        cumulative_return = self.cumulative_return

        values: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.values, Unset):
            values = []
            for values_item_data in self.values:
                values_item = values_item_data.to_dict()
                values.append(values_item)

        values_downsampled = self.values_downsampled

        deployed_index_id: None | str | Unset
        if isinstance(self.deployed_index_id, Unset):
            deployed_index_id = UNSET
        else:
            deployed_index_id = self.deployed_index_id

        error: None | str | Unset
        if isinstance(self.error, Unset):
            error = UNSET
        else:
            error = self.error

        hint = self.hint

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if ok is not UNSET:
            field_dict["ok"] = ok
        if status is not UNSET:
            field_dict["status"] = status
        if backtest_id is not UNSET:
            field_dict["backtest_id"] = backtest_id
        if created_at is not UNSET:
            field_dict["created_at"] = created_at
        if name is not UNSET:
            field_dict["name"] = name
        if values_count is not UNSET:
            field_dict["values_count"] = values_count
        if holdings_events is not UNSET:
            field_dict["holdings_events"] = holdings_events
        if start is not UNSET:
            field_dict["start"] = start
        if end is not UNSET:
            field_dict["end"] = end
        if cumulative_return is not UNSET:
            field_dict["cumulative_return"] = cumulative_return
        if values is not UNSET:
            field_dict["values"] = values
        if values_downsampled is not UNSET:
            field_dict["values_downsampled"] = values_downsampled
        if deployed_index_id is not UNSET:
            field_dict["deployed_index_id"] = deployed_index_id
        if error is not UNSET:
            field_dict["error"] = error
        if hint is not UNSET:
            field_dict["hint"] = hint

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.get_backtest_response_200_end import GetBacktestResponse200End
        from ..models.get_backtest_response_200_start import GetBacktestResponse200Start
        from ..models.index_value import IndexValue

        d = dict(src_dict)
        ok = d.pop("ok", UNSET)

        _status = d.pop("status", UNSET)
        status: GetBacktestResponse200Status | Unset
        if isinstance(_status, Unset):
            status = UNSET
        else:
            status = GetBacktestResponse200Status(_status)

        backtest_id = d.pop("backtest_id", UNSET)

        created_at = d.pop("created_at", UNSET)

        def _parse_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        name = _parse_name(d.pop("name", UNSET))

        values_count = d.pop("values_count", UNSET)

        def _parse_holdings_events(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        holdings_events = _parse_holdings_events(d.pop("holdings_events", UNSET))

        _start = d.pop("start", UNSET)
        start: GetBacktestResponse200Start | Unset
        if isinstance(_start, Unset):
            start = UNSET
        else:
            start = GetBacktestResponse200Start.from_dict(_start)

        _end = d.pop("end", UNSET)
        end: GetBacktestResponse200End | Unset
        if isinstance(_end, Unset):
            end = UNSET
        else:
            end = GetBacktestResponse200End.from_dict(_end)

        cumulative_return = d.pop("cumulative_return", UNSET)

        _values = d.pop("values", UNSET)
        values: list[IndexValue] | Unset = UNSET
        if _values is not UNSET:
            values = []
            for values_item_data in _values:
                values_item = IndexValue.from_dict(values_item_data)

                values.append(values_item)

        values_downsampled = d.pop("values_downsampled", UNSET)

        def _parse_deployed_index_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        deployed_index_id = _parse_deployed_index_id(d.pop("deployed_index_id", UNSET))

        def _parse_error(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        error = _parse_error(d.pop("error", UNSET))

        hint = d.pop("hint", UNSET)

        get_backtest_response_200 = cls(
            ok=ok,
            status=status,
            backtest_id=backtest_id,
            created_at=created_at,
            name=name,
            values_count=values_count,
            holdings_events=holdings_events,
            start=start,
            end=end,
            cumulative_return=cumulative_return,
            values=values,
            values_downsampled=values_downsampled,
            deployed_index_id=deployed_index_id,
            error=error,
            hint=hint,
        )

        get_backtest_response_200.additional_properties = d
        return get_backtest_response_200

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
