from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="CreateDatasetBody")


@_attrs_define
class CreateDatasetBody:
    """
    Attributes:
        name (str | Unset):  Default: 'Untitled Dataset'.
        description (str | Unset):
        team_id (str | Unset): Owning team.
        get_presigned_url (bool | Unset): Also return an upload slot under `presigned_url` in the same call, skipping
            `POST /dataset/{dataset_id}/presigned_url`. Send `file_type` (and optionally `file_name`) alongside it;
            `file_type` defaults to `text/csv`.
    """

    name: str | Unset = "Untitled Dataset"
    description: str | Unset = UNSET
    team_id: str | Unset = UNSET
    get_presigned_url: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        name = self.name

        description = self.description

        team_id = self.team_id

        get_presigned_url = self.get_presigned_url

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if name is not UNSET:
            field_dict["name"] = name
        if description is not UNSET:
            field_dict["description"] = description
        if team_id is not UNSET:
            field_dict["team_id"] = team_id
        if get_presigned_url is not UNSET:
            field_dict["get_presigned_url"] = get_presigned_url

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        name = d.pop("name", UNSET)

        description = d.pop("description", UNSET)

        team_id = d.pop("team_id", UNSET)

        get_presigned_url = d.pop("get_presigned_url", UNSET)

        create_dataset_body = cls(
            name=name,
            description=description,
            team_id=team_id,
            get_presigned_url=get_presigned_url,
        )

        create_dataset_body.additional_properties = d
        return create_dataset_body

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
