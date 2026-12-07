from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.mutate_dataset_body_mutation import MutateDatasetBodyMutation
from ..types import UNSET, Unset

T = TypeVar("T", bound="MutateDatasetBody")


@_attrs_define
class MutateDatasetBody:
    """
    Attributes:
        mutation (MutateDatasetBodyMutation):
        mutation_data_url (str | Unset): URL of the uploaded file. Required for `append` and `replace`.
    """

    mutation: MutateDatasetBodyMutation
    mutation_data_url: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        mutation = self.mutation.value

        mutation_data_url = self.mutation_data_url

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "mutation": mutation,
            }
        )
        if mutation_data_url is not UNSET:
            field_dict["mutation_data_url"] = mutation_data_url

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        mutation = MutateDatasetBodyMutation(d.pop("mutation"))

        mutation_data_url = d.pop("mutation_data_url", UNSET)

        mutate_dataset_body = cls(
            mutation=mutation,
            mutation_data_url=mutation_data_url,
        )

        mutate_dataset_body.additional_properties = d
        return mutate_dataset_body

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
