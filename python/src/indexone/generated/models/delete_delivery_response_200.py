from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.delete_delivery_response_200_trigger_notification import (
        DeleteDeliveryResponse200TriggerNotification,
    )


T = TypeVar("T", bound="DeleteDeliveryResponse200")


@_attrs_define
class DeleteDeliveryResponse200:
    """
    Attributes:
        deleted (str | Unset):
        trigger_notification (DeleteDeliveryResponse200TriggerNotification | Unset):
    """

    deleted: str | Unset = UNSET
    trigger_notification: DeleteDeliveryResponse200TriggerNotification | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        deleted = self.deleted

        trigger_notification: dict[str, Any] | Unset = UNSET
        if not isinstance(self.trigger_notification, Unset):
            trigger_notification = self.trigger_notification.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if deleted is not UNSET:
            field_dict["deleted"] = deleted
        if trigger_notification is not UNSET:
            field_dict["trigger_notification"] = trigger_notification

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.delete_delivery_response_200_trigger_notification import (
            DeleteDeliveryResponse200TriggerNotification,
        )

        d = dict(src_dict)
        deleted = d.pop("deleted", UNSET)

        _trigger_notification = d.pop("trigger_notification", UNSET)
        trigger_notification: DeleteDeliveryResponse200TriggerNotification | Unset
        if isinstance(_trigger_notification, Unset):
            trigger_notification = UNSET
        else:
            trigger_notification = (
                DeleteDeliveryResponse200TriggerNotification.from_dict(
                    _trigger_notification
                )
            )

        delete_delivery_response_200 = cls(
            deleted=deleted,
            trigger_notification=trigger_notification,
        )

        delete_delivery_response_200.additional_properties = d
        return delete_delivery_response_200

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
