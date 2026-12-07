from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="SignUpBody")


@_attrs_define
class SignUpBody:
    """
    Attributes:
        username (str): Email address. Lower-cased server-side.
        password (str): At least 8 characters, with an upper-case letter, a lower-case letter, a number and a symbol,
            and no space at either end.
        firstname (str | Unset):
        lastname (str | Unset):
        company (str | Unset):
        position (str | Unset):
        industry (str | Unset):
        use_case (str | Unset):
        country (str | Unset):
        company_type (str | Unset):
        heard_about (str | Unset):
        captcha_token (str | Unset): A reCAPTCHA token (the console's form sends one). Without it, the per-IP limit
            applies.
        hubspot_only (bool | Unset): Create only a CRM contact, no user account.
    """

    username: str
    password: str
    firstname: str | Unset = UNSET
    lastname: str | Unset = UNSET
    company: str | Unset = UNSET
    position: str | Unset = UNSET
    industry: str | Unset = UNSET
    use_case: str | Unset = UNSET
    country: str | Unset = UNSET
    company_type: str | Unset = UNSET
    heard_about: str | Unset = UNSET
    captcha_token: str | Unset = UNSET
    hubspot_only: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        username = self.username

        password = self.password

        firstname = self.firstname

        lastname = self.lastname

        company = self.company

        position = self.position

        industry = self.industry

        use_case = self.use_case

        country = self.country

        company_type = self.company_type

        heard_about = self.heard_about

        captcha_token = self.captcha_token

        hubspot_only = self.hubspot_only

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "username": username,
                "password": password,
            }
        )
        if firstname is not UNSET:
            field_dict["firstname"] = firstname
        if lastname is not UNSET:
            field_dict["lastname"] = lastname
        if company is not UNSET:
            field_dict["company"] = company
        if position is not UNSET:
            field_dict["position"] = position
        if industry is not UNSET:
            field_dict["industry"] = industry
        if use_case is not UNSET:
            field_dict["use_case"] = use_case
        if country is not UNSET:
            field_dict["country"] = country
        if company_type is not UNSET:
            field_dict["company_type"] = company_type
        if heard_about is not UNSET:
            field_dict["heard_about"] = heard_about
        if captcha_token is not UNSET:
            field_dict["captcha_token"] = captcha_token
        if hubspot_only is not UNSET:
            field_dict["hubspot_only"] = hubspot_only

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        username = d.pop("username")

        password = d.pop("password")

        firstname = d.pop("firstname", UNSET)

        lastname = d.pop("lastname", UNSET)

        company = d.pop("company", UNSET)

        position = d.pop("position", UNSET)

        industry = d.pop("industry", UNSET)

        use_case = d.pop("use_case", UNSET)

        country = d.pop("country", UNSET)

        company_type = d.pop("company_type", UNSET)

        heard_about = d.pop("heard_about", UNSET)

        captcha_token = d.pop("captcha_token", UNSET)

        hubspot_only = d.pop("hubspot_only", UNSET)

        sign_up_body = cls(
            username=username,
            password=password,
            firstname=firstname,
            lastname=lastname,
            company=company,
            position=position,
            industry=industry,
            use_case=use_case,
            country=country,
            company_type=company_type,
            heard_about=heard_about,
            captcha_token=captcha_token,
            hubspot_only=hubspot_only,
        )

        sign_up_body.additional_properties = d
        return sign_up_body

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
