from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.validate_response_200_columns_item import (
        ValidateResponse200ColumnsItem,
    )
    from ..models.validate_response_200_dates import ValidateResponse200Dates
    from ..models.validate_response_200_issues_item import ValidateResponse200IssuesItem
    from ..models.validate_response_200_state import ValidateResponse200State
    from ..models.validate_response_200_suggested_schema import (
        ValidateResponse200SuggestedSchema,
    )


T = TypeVar("T", bound="ValidateResponse200")


@_attrs_define
class ValidateResponse200:
    """
    Attributes:
        ok (bool | Unset): No errors were found. Never means "you may not commit".
        type_ (str | Unset): `dataset` for a dataset report.
        row_count (float | Unset):
        state (ValidateResponse200State | Unset): Aggregate flags: error / warning / info.
        issues (list[ValidateResponse200IssuesItem] | Unset): severity, code, message, scope, and for a dataset the
            `column` and example values.
        columns (list[ValidateResponse200ColumnsItem] | Unset): Per column: dtype, declared semantic type, invalid
            counts and reference-resolution results.
        dates (ValidateResponse200Dates | Unset): Parsed/unparsed counts, min, max, and `new_dates` — the ones that will
            fire a dataset trigger.
        suggested_schema (ValidateResponse200SuggestedSchema | Unset): Returned when no schema was supplied. A
            suggestion to pre-fill a form, never applied on its own.
    """

    ok: bool | Unset = UNSET
    type_: str | Unset = UNSET
    row_count: float | Unset = UNSET
    state: ValidateResponse200State | Unset = UNSET
    issues: list[ValidateResponse200IssuesItem] | Unset = UNSET
    columns: list[ValidateResponse200ColumnsItem] | Unset = UNSET
    dates: ValidateResponse200Dates | Unset = UNSET
    suggested_schema: ValidateResponse200SuggestedSchema | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        ok = self.ok

        type_ = self.type_

        row_count = self.row_count

        state: dict[str, Any] | Unset = UNSET
        if not isinstance(self.state, Unset):
            state = self.state.to_dict()

        issues: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.issues, Unset):
            issues = []
            for issues_item_data in self.issues:
                issues_item = issues_item_data.to_dict()
                issues.append(issues_item)

        columns: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.columns, Unset):
            columns = []
            for columns_item_data in self.columns:
                columns_item = columns_item_data.to_dict()
                columns.append(columns_item)

        dates: dict[str, Any] | Unset = UNSET
        if not isinstance(self.dates, Unset):
            dates = self.dates.to_dict()

        suggested_schema: dict[str, Any] | Unset = UNSET
        if not isinstance(self.suggested_schema, Unset):
            suggested_schema = self.suggested_schema.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if ok is not UNSET:
            field_dict["ok"] = ok
        if type_ is not UNSET:
            field_dict["type"] = type_
        if row_count is not UNSET:
            field_dict["row_count"] = row_count
        if state is not UNSET:
            field_dict["state"] = state
        if issues is not UNSET:
            field_dict["issues"] = issues
        if columns is not UNSET:
            field_dict["columns"] = columns
        if dates is not UNSET:
            field_dict["dates"] = dates
        if suggested_schema is not UNSET:
            field_dict["suggested_schema"] = suggested_schema

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.validate_response_200_columns_item import (
            ValidateResponse200ColumnsItem,
        )
        from ..models.validate_response_200_dates import ValidateResponse200Dates
        from ..models.validate_response_200_issues_item import (
            ValidateResponse200IssuesItem,
        )
        from ..models.validate_response_200_state import ValidateResponse200State
        from ..models.validate_response_200_suggested_schema import (
            ValidateResponse200SuggestedSchema,
        )

        d = dict(src_dict)
        ok = d.pop("ok", UNSET)

        type_ = d.pop("type", UNSET)

        row_count = d.pop("row_count", UNSET)

        _state = d.pop("state", UNSET)
        state: ValidateResponse200State | Unset
        if isinstance(_state, Unset):
            state = UNSET
        else:
            state = ValidateResponse200State.from_dict(_state)

        _issues = d.pop("issues", UNSET)
        issues: list[ValidateResponse200IssuesItem] | Unset = UNSET
        if _issues is not UNSET:
            issues = []
            for issues_item_data in _issues:
                issues_item = ValidateResponse200IssuesItem.from_dict(issues_item_data)

                issues.append(issues_item)

        _columns = d.pop("columns", UNSET)
        columns: list[ValidateResponse200ColumnsItem] | Unset = UNSET
        if _columns is not UNSET:
            columns = []
            for columns_item_data in _columns:
                columns_item = ValidateResponse200ColumnsItem.from_dict(
                    columns_item_data
                )

                columns.append(columns_item)

        _dates = d.pop("dates", UNSET)
        dates: ValidateResponse200Dates | Unset
        if isinstance(_dates, Unset):
            dates = UNSET
        else:
            dates = ValidateResponse200Dates.from_dict(_dates)

        _suggested_schema = d.pop("suggested_schema", UNSET)
        suggested_schema: ValidateResponse200SuggestedSchema | Unset
        if isinstance(_suggested_schema, Unset):
            suggested_schema = UNSET
        else:
            suggested_schema = ValidateResponse200SuggestedSchema.from_dict(
                _suggested_schema
            )

        validate_response_200 = cls(
            ok=ok,
            type_=type_,
            row_count=row_count,
            state=state,
            issues=issues,
            columns=columns,
            dates=dates,
            suggested_schema=suggested_schema,
        )

        validate_response_200.additional_properties = d
        return validate_response_200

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
