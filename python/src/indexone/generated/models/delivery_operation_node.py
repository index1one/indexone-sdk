from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.delivery_operation_node_input_item import (
        DeliveryOperationNodeInputItem,
    )
    from ..models.delivery_operation_node_parameters import (
        DeliveryOperationNodeParameters,
    )


T = TypeVar("T", bound="DeliveryOperationNode")


@_attrs_define
class DeliveryOperationNode:
    """One node of a delivery's `operations` list — the same operation object a workflow uses. A delivery is an ordinary
    workflow: a trigger, then either an `index_panel` payload node and a `send_email` / `send_webhook` / `send_sftp` /
    `send_s3` channel node, or a single partner node (`send_alphabot`, `send_alphathena`, `send_stratifi`,
    `send_refinitiv`) that reads, formats and transports the data itself. Every operation and its parameters are listed
    in the live catalog at `GET /schema`.

        Attributes:
            id (str): Node id, unique within the list. Downstream nodes wire to it by this id. Example: delivery_trigger.
            operation (str): Operation name from the catalog, e.g. `index_event_trigger`, `trigger`, `manual_trigger`,
                `index_panel`, `send_email`.
            use_cache (bool | Unset): Whether the engine may reuse a cached result for this node. Delivery nodes are written
                with `false`.
            input_ (list[DeliveryOperationNodeInputItem] | Unset): Upstream nodes. Each entry is an object whose single key
                is `$ref`, set to an upstream node's `id` — see the request example. A trigger has no input.
            parameters (DeliveryOperationNodeParameters | Unset): Parameters for that operation. A parameter may take an
                upstream node's output instead of a literal value by using the same `$ref` form against that node's output path,
                e.g. the trigger's `fired_index_ids`.
    """

    id: str
    operation: str
    use_cache: bool | Unset = UNSET
    input_: list[DeliveryOperationNodeInputItem] | Unset = UNSET
    parameters: DeliveryOperationNodeParameters | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        operation = self.operation

        use_cache = self.use_cache

        input_: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.input_, Unset):
            input_ = []
            for input_item_data in self.input_:
                input_item = input_item_data.to_dict()
                input_.append(input_item)

        parameters: dict[str, Any] | Unset = UNSET
        if not isinstance(self.parameters, Unset):
            parameters = self.parameters.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "operation": operation,
            }
        )
        if use_cache is not UNSET:
            field_dict["use_cache"] = use_cache
        if input_ is not UNSET:
            field_dict["input"] = input_
        if parameters is not UNSET:
            field_dict["parameters"] = parameters

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.delivery_operation_node_input_item import (
            DeliveryOperationNodeInputItem,
        )
        from ..models.delivery_operation_node_parameters import (
            DeliveryOperationNodeParameters,
        )

        d = dict(src_dict)
        id = d.pop("id")

        operation = d.pop("operation")

        use_cache = d.pop("use_cache", UNSET)

        _input_ = d.pop("input", UNSET)
        input_: list[DeliveryOperationNodeInputItem] | Unset = UNSET
        if _input_ is not UNSET:
            input_ = []
            for input_item_data in _input_:
                input_item = DeliveryOperationNodeInputItem.from_dict(input_item_data)

                input_.append(input_item)

        _parameters = d.pop("parameters", UNSET)
        parameters: DeliveryOperationNodeParameters | Unset
        if isinstance(_parameters, Unset):
            parameters = UNSET
        else:
            parameters = DeliveryOperationNodeParameters.from_dict(_parameters)

        delivery_operation_node = cls(
            id=id,
            operation=operation,
            use_cache=use_cache,
            input_=input_,
            parameters=parameters,
        )

        delivery_operation_node.additional_properties = d
        return delivery_operation_node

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
