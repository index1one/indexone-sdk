from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.operation_input_item import OperationInputItem
    from ..models.operation_parameters import OperationParameters


T = TypeVar("T", bound="Operation")


@_attrs_define
class Operation:
    """One node of a workflow's operation graph.

    Attributes:
        id (str): Unique within the workflow; other operations wire to it by this id.
        operation (str): An operation name from `GET /schema`.
        parameters (OperationParameters | Unset): The operation's parameters, as `GET /schema` lists them. A value
            `{"$ref": "<op_id>.output#<column>"}` takes an upstream operation's output.
        input_ (list[OperationInputItem] | Unset): The operations this one runs after, each as `{"$ref": "<op_id>"}`.
    """

    id: str
    operation: str
    parameters: OperationParameters | Unset = UNSET
    input_: list[OperationInputItem] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        operation = self.operation

        parameters: dict[str, Any] | Unset = UNSET
        if not isinstance(self.parameters, Unset):
            parameters = self.parameters.to_dict()

        input_: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.input_, Unset):
            input_ = []
            for input_item_data in self.input_:
                input_item = input_item_data.to_dict()
                input_.append(input_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "operation": operation,
            }
        )
        if parameters is not UNSET:
            field_dict["parameters"] = parameters
        if input_ is not UNSET:
            field_dict["input"] = input_

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.operation_input_item import OperationInputItem
        from ..models.operation_parameters import OperationParameters

        d = dict(src_dict)
        id = d.pop("id")

        operation = d.pop("operation")

        _parameters = d.pop("parameters", UNSET)
        parameters: OperationParameters | Unset
        if isinstance(_parameters, Unset):
            parameters = UNSET
        else:
            parameters = OperationParameters.from_dict(_parameters)

        _input_ = d.pop("input", UNSET)
        input_: list[OperationInputItem] | Unset = UNSET
        if _input_ is not UNSET:
            input_ = []
            for input_item_data in _input_:
                input_item = OperationInputItem.from_dict(input_item_data)

                input_.append(input_item)

        operation = cls(
            id=id,
            operation=operation,
            parameters=parameters,
            input_=input_,
        )

        operation.additional_properties = d
        return operation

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
