from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="SignInResponse200")


@_attrs_define
class SignInResponse200:
    """
    Attributes:
        id_token (str): Cognito id token (JWT). Send as `Authorization`, no prefix.
        refresh_token (str): Long-lived; exchange at `POST /refresh_token`.
        expires_in (int): Lifetime of `id_token` in seconds.
        primary_team (None | str | Unset): The team the account acts as: the `{id}` for `POST /teams/{id}/keys`.
    """

    id_token: str
    refresh_token: str
    expires_in: int
    primary_team: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id_token = self.id_token

        refresh_token = self.refresh_token

        expires_in = self.expires_in

        primary_team: None | str | Unset
        if isinstance(self.primary_team, Unset):
            primary_team = UNSET
        else:
            primary_team = self.primary_team

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id_token": id_token,
                "refresh_token": refresh_token,
                "expires_in": expires_in,
            }
        )
        if primary_team is not UNSET:
            field_dict["primary_team"] = primary_team

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        id_token = d.pop("id_token")

        refresh_token = d.pop("refresh_token")

        expires_in = d.pop("expires_in")

        def _parse_primary_team(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        primary_team = _parse_primary_team(d.pop("primary_team", UNSET))

        sign_in_response_200 = cls(
            id_token=id_token,
            refresh_token=refresh_token,
            expires_in=expires_in,
            primary_team=primary_team,
        )

        sign_in_response_200.additional_properties = d
        return sign_in_response_200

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
