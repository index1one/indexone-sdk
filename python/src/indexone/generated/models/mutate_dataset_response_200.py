from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.mutate_dataset_response_200_dataset import (
        MutateDatasetResponse200Dataset,
    )
    from ..models.mutate_dataset_response_200_deletion import (
        MutateDatasetResponse200Deletion,
    )
    from ..models.mutate_dataset_response_200_trigger_notification import (
        MutateDatasetResponse200TriggerNotification,
    )


T = TypeVar("T", bound="MutateDatasetResponse200")


@_attrs_define
class MutateDatasetResponse200:
    """
    Attributes:
        dataset (MutateDatasetResponse200Dataset | Unset):
        trigger_notification (MutateDatasetResponse200TriggerNotification | Unset):
        deletion (MutateDatasetResponse200Deletion | Unset): Only for `mutation: delete`.
    """

    dataset: MutateDatasetResponse200Dataset | Unset = UNSET
    trigger_notification: MutateDatasetResponse200TriggerNotification | Unset = UNSET
    deletion: MutateDatasetResponse200Deletion | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        dataset: dict[str, Any] | Unset = UNSET
        if not isinstance(self.dataset, Unset):
            dataset = self.dataset.to_dict()

        trigger_notification: dict[str, Any] | Unset = UNSET
        if not isinstance(self.trigger_notification, Unset):
            trigger_notification = self.trigger_notification.to_dict()

        deletion: dict[str, Any] | Unset = UNSET
        if not isinstance(self.deletion, Unset):
            deletion = self.deletion.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if dataset is not UNSET:
            field_dict["dataset"] = dataset
        if trigger_notification is not UNSET:
            field_dict["trigger_notification"] = trigger_notification
        if deletion is not UNSET:
            field_dict["deletion"] = deletion

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.mutate_dataset_response_200_dataset import (
            MutateDatasetResponse200Dataset,
        )
        from ..models.mutate_dataset_response_200_deletion import (
            MutateDatasetResponse200Deletion,
        )
        from ..models.mutate_dataset_response_200_trigger_notification import (
            MutateDatasetResponse200TriggerNotification,
        )

        d = dict(src_dict)
        _dataset = d.pop("dataset", UNSET)
        dataset: MutateDatasetResponse200Dataset | Unset
        if isinstance(_dataset, Unset):
            dataset = UNSET
        else:
            dataset = MutateDatasetResponse200Dataset.from_dict(_dataset)

        _trigger_notification = d.pop("trigger_notification", UNSET)
        trigger_notification: MutateDatasetResponse200TriggerNotification | Unset
        if isinstance(_trigger_notification, Unset):
            trigger_notification = UNSET
        else:
            trigger_notification = (
                MutateDatasetResponse200TriggerNotification.from_dict(
                    _trigger_notification
                )
            )

        _deletion = d.pop("deletion", UNSET)
        deletion: MutateDatasetResponse200Deletion | Unset
        if isinstance(_deletion, Unset):
            deletion = UNSET
        else:
            deletion = MutateDatasetResponse200Deletion.from_dict(_deletion)

        mutate_dataset_response_200 = cls(
            dataset=dataset,
            trigger_notification=trigger_notification,
            deletion=deletion,
        )

        mutate_dataset_response_200.additional_properties = d
        return mutate_dataset_response_200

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
