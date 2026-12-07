from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.operation_result_metadata import OperationResultMetadata
    from ..models.operation_result_state import OperationResultState


T = TypeVar("T", bound="OperationResult")


@_attrs_define
class OperationResult:
    """One operation's outcome in a `POST /execute` answer.

    Attributes:
        state (OperationResultState | Unset): Flags (`completed`, `error`, `warning`, `skipped`, `suspended`, ...).
            `error: true` means the operation failed, and `message` says why.
        output (Any | Unset): What the operation returned. A table comes column-wise, `{column: [values]}`, with numbers
            rounded to 2 decimal places; the index read operations take `format: "dict"` for full-precision rows instead.
        message (str | Unset):
        metadata (OperationResultMetadata | Unset): `execution_start`, `execution_end` and `duration_ms`, plus anything
            the operation adds.
    """

    state: OperationResultState | Unset = UNSET
    output: Any | Unset = UNSET
    message: str | Unset = UNSET
    metadata: OperationResultMetadata | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        state: dict[str, Any] | Unset = UNSET
        if not isinstance(self.state, Unset):
            state = self.state.to_dict()

        output = self.output

        message = self.message

        metadata: dict[str, Any] | Unset = UNSET
        if not isinstance(self.metadata, Unset):
            metadata = self.metadata.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if state is not UNSET:
            field_dict["state"] = state
        if output is not UNSET:
            field_dict["output"] = output
        if message is not UNSET:
            field_dict["message"] = message
        if metadata is not UNSET:
            field_dict["metadata"] = metadata

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.operation_result_metadata import OperationResultMetadata
        from ..models.operation_result_state import OperationResultState

        d = dict(src_dict)
        _state = d.pop("state", UNSET)
        state: OperationResultState | Unset
        if isinstance(_state, Unset):
            state = UNSET
        else:
            state = OperationResultState.from_dict(_state)

        output = d.pop("output", UNSET)

        message = d.pop("message", UNSET)

        _metadata = d.pop("metadata", UNSET)
        metadata: OperationResultMetadata | Unset
        if isinstance(_metadata, Unset):
            metadata = UNSET
        else:
            metadata = OperationResultMetadata.from_dict(_metadata)

        operation_result = cls(
            state=state,
            output=output,
            message=message,
            metadata=metadata,
        )

        operation_result.additional_properties = d
        return operation_result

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
