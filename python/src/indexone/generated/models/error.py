from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.error_issues_item import ErrorIssuesItem


T = TypeVar("T", bound="Error")


@_attrs_define
class Error:
    """The one API error shape, from the handlers, the worker and the gateway alike: a human `error`, a machine `code` to
    branch on, and `issues` on a validation 422. Some refusals add a field, such as `action` on a plan refusal (`402`).

        Example:
            {'error': 'workflow not found', 'code': 'not_found'}

        Attributes:
            error (str): Human-readable error text.
            code (str): Stable machine string to branch on: the status's own code (`invalid_request`, `unauthenticated`,
                `billing_required`, `forbidden`, `not_found`, `conflict`, `validation_failed`, `rate_limited`, `internal_error`,
                `upstream_error`, `timeout`) or a more specific one (`invalid_api_key`, `payment_failed`, `payment_required`, a
                Cognito exception name on the auth routes).
            issues (list[ErrorIssuesItem] | Unset): Structured validation problems (`severity`, `code`, `message`, `path`,
                `operation_id`), on a workflow-validation 422.
    """

    error: str
    code: str
    issues: list[ErrorIssuesItem] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        error = self.error

        code = self.code

        issues: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.issues, Unset):
            issues = []
            for issues_item_data in self.issues:
                issues_item = issues_item_data.to_dict()
                issues.append(issues_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "error": error,
                "code": code,
            }
        )
        if issues is not UNSET:
            field_dict["issues"] = issues

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.error_issues_item import ErrorIssuesItem

        d = dict(src_dict)
        error = d.pop("error")

        code = d.pop("code")

        _issues = d.pop("issues", UNSET)
        issues: list[ErrorIssuesItem] | Unset = UNSET
        if _issues is not UNSET:
            issues = []
            for issues_item_data in _issues:
                issues_item = ErrorIssuesItem.from_dict(issues_item_data)

                issues.append(issues_item)

        error = cls(
            error=error,
            code=code,
            issues=issues,
        )

        error.additional_properties = d
        return error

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
