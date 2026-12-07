from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.refresh_token_response_200_status import RefreshTokenResponse200Status
from ..types import UNSET, Unset

T = TypeVar("T", bound="RefreshTokenResponse200")


@_attrs_define
class RefreshTokenResponse200:
    """
    Attributes:
        id_token (str):
        expires_in (int | Unset):
        status (RefreshTokenResponse200Status | Unset):
    """

    id_token: str
    expires_in: int | Unset = UNSET
    status: RefreshTokenResponse200Status | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id_token = self.id_token

        expires_in = self.expires_in

        status: str | Unset = UNSET
        if not isinstance(self.status, Unset):
            status = self.status.value

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id_token": id_token,
            }
        )
        if expires_in is not UNSET:
            field_dict["expires_in"] = expires_in
        if status is not UNSET:
            field_dict["status"] = status

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        id_token = d.pop("id_token")

        expires_in = d.pop("expires_in", UNSET)

        _status = d.pop("status", UNSET)
        status: RefreshTokenResponse200Status | Unset
        if isinstance(_status, Unset):
            status = UNSET
        else:
            status = RefreshTokenResponse200Status(_status)

        refresh_token_response_200 = cls(
            id_token=id_token,
            expires_in=expires_in,
            status=status,
        )

        refresh_token_response_200.additional_properties = d
        return refresh_token_response_200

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
