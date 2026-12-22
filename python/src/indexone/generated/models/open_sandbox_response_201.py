from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="OpenSandboxResponse201")


@_attrs_define
class OpenSandboxResponse201:
    """
    Attributes:
        team_id (str):
        api_key (str): Send it in `x-api-key`.
        expires_at (str): `YYYY-MM-DD HH:MM:SS`, UTC.
        claim_url (str): Where a person signs up to keep the sandbox. It works once, and whoever signs up through it
            owns the work: send it to your user only.
        hint (str): What to do with the key and the link.
    """

    team_id: str
    api_key: str
    expires_at: str
    claim_url: str
    hint: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        team_id = self.team_id

        api_key = self.api_key

        expires_at = self.expires_at

        claim_url = self.claim_url

        hint = self.hint

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "team_id": team_id,
                "api_key": api_key,
                "expires_at": expires_at,
                "claim_url": claim_url,
                "hint": hint,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        team_id = d.pop("team_id")

        api_key = d.pop("api_key")

        expires_at = d.pop("expires_at")

        claim_url = d.pop("claim_url")

        hint = d.pop("hint")

        open_sandbox_response_201 = cls(
            team_id=team_id,
            api_key=api_key,
            expires_at=expires_at,
            claim_url=claim_url,
            hint=hint,
        )

        open_sandbox_response_201.additional_properties = d
        return open_sandbox_response_201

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
