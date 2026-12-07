from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.create_dataset_response_200_dataset import (
        CreateDatasetResponse200Dataset,
    )
    from ..models.create_dataset_response_200_presigned_url import (
        CreateDatasetResponse200PresignedUrl,
    )
    from ..models.create_dataset_response_200_team_data import (
        CreateDatasetResponse200TeamData,
    )


T = TypeVar("T", bound="CreateDatasetResponse200")


@_attrs_define
class CreateDatasetResponse200:
    """
    Attributes:
        dataset (CreateDatasetResponse200Dataset | Unset):
        team_data (CreateDatasetResponse200TeamData | Unset):
        presigned_url (CreateDatasetResponse200PresignedUrl | Unset): Only when `get_presigned_url` was true.
    """

    dataset: CreateDatasetResponse200Dataset | Unset = UNSET
    team_data: CreateDatasetResponse200TeamData | Unset = UNSET
    presigned_url: CreateDatasetResponse200PresignedUrl | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        dataset: dict[str, Any] | Unset = UNSET
        if not isinstance(self.dataset, Unset):
            dataset = self.dataset.to_dict()

        team_data: dict[str, Any] | Unset = UNSET
        if not isinstance(self.team_data, Unset):
            team_data = self.team_data.to_dict()

        presigned_url: dict[str, Any] | Unset = UNSET
        if not isinstance(self.presigned_url, Unset):
            presigned_url = self.presigned_url.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if dataset is not UNSET:
            field_dict["dataset"] = dataset
        if team_data is not UNSET:
            field_dict["team_data"] = team_data
        if presigned_url is not UNSET:
            field_dict["presigned_url"] = presigned_url

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.create_dataset_response_200_dataset import (
            CreateDatasetResponse200Dataset,
        )
        from ..models.create_dataset_response_200_presigned_url import (
            CreateDatasetResponse200PresignedUrl,
        )
        from ..models.create_dataset_response_200_team_data import (
            CreateDatasetResponse200TeamData,
        )

        d = dict(src_dict)
        _dataset = d.pop("dataset", UNSET)
        dataset: CreateDatasetResponse200Dataset | Unset
        if isinstance(_dataset, Unset):
            dataset = UNSET
        else:
            dataset = CreateDatasetResponse200Dataset.from_dict(_dataset)

        _team_data = d.pop("team_data", UNSET)
        team_data: CreateDatasetResponse200TeamData | Unset
        if isinstance(_team_data, Unset):
            team_data = UNSET
        else:
            team_data = CreateDatasetResponse200TeamData.from_dict(_team_data)

        _presigned_url = d.pop("presigned_url", UNSET)
        presigned_url: CreateDatasetResponse200PresignedUrl | Unset
        if isinstance(_presigned_url, Unset):
            presigned_url = UNSET
        else:
            presigned_url = CreateDatasetResponse200PresignedUrl.from_dict(
                _presigned_url
            )

        create_dataset_response_200 = cls(
            dataset=dataset,
            team_data=team_data,
            presigned_url=presigned_url,
        )

        create_dataset_response_200.additional_properties = d
        return create_dataset_response_200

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
