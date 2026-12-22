from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="ConfirmSignUpBody")


@_attrs_define
class ConfirmSignUpBody:
    """
    Attributes:
        username (str):
        confirmation_code (str):
        claim (str | Unset): Keeps a sandbox: the `claim` value in its `claim_url` (`POST /sandboxes`). One that is
            wrong, used or expired is ignored.
    """

    username: str
    confirmation_code: str
    claim: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        username = self.username

        confirmation_code = self.confirmation_code

        claim = self.claim

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "username": username,
                "confirmation_code": confirmation_code,
            }
        )
        if claim is not UNSET:
            field_dict["claim"] = claim

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        username = d.pop("username")

        confirmation_code = d.pop("confirmation_code")

        claim = d.pop("claim", UNSET)

        confirm_sign_up_body = cls(
            username=username,
            confirmation_code=confirmation_code,
            claim=claim,
        )

        confirm_sign_up_body.additional_properties = d
        return confirm_sign_up_body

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
