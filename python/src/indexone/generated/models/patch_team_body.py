from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.patch_team_body_defaults import PatchTeamBodyDefaults
    from ..models.patch_team_body_details import PatchTeamBodyDetails
    from ..models.patch_team_body_factsheet_settings import (
        PatchTeamBodyFactsheetSettings,
    )
    from ..models.patch_team_body_integration import PatchTeamBodyIntegration


T = TypeVar("T", bound="PatchTeamBody")


@_attrs_define
class PatchTeamBody:
    """
    Attributes:
        make_admin (list[str] | str | Unset): User id, or list of user ids, to promote.
        remove_admin (list[str] | str | Unset): User id, or list of user ids, to demote.
        remove_member (list[str] | str | Unset): User id, or list of user ids, to remove from the team.
        delete_backtest (list[str] | str | Unset): Backtest id, or list of backtest ids, to delete. Example:
            bkt_9Fq2LmVt41Xe.
        details (PatchTeamBodyDetails | Unset):
        defaults (PatchTeamBodyDefaults | Unset):
        factsheet_settings (PatchTeamBodyFactsheetSettings | Unset):
        add_entity (str | Unset): A team id.
        remove_entity (str | Unset): A team id.
        integration (PatchTeamBodyIntegration | Unset):
        remove_integration (str | Unset):
    """

    make_admin: list[str] | str | Unset = UNSET
    remove_admin: list[str] | str | Unset = UNSET
    remove_member: list[str] | str | Unset = UNSET
    delete_backtest: list[str] | str | Unset = UNSET
    details: PatchTeamBodyDetails | Unset = UNSET
    defaults: PatchTeamBodyDefaults | Unset = UNSET
    factsheet_settings: PatchTeamBodyFactsheetSettings | Unset = UNSET
    add_entity: str | Unset = UNSET
    remove_entity: str | Unset = UNSET
    integration: PatchTeamBodyIntegration | Unset = UNSET
    remove_integration: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        make_admin: list[str] | str | Unset
        if isinstance(self.make_admin, Unset):
            make_admin = UNSET
        elif isinstance(self.make_admin, list):
            make_admin = self.make_admin

        else:
            make_admin = self.make_admin

        remove_admin: list[str] | str | Unset
        if isinstance(self.remove_admin, Unset):
            remove_admin = UNSET
        elif isinstance(self.remove_admin, list):
            remove_admin = self.remove_admin

        else:
            remove_admin = self.remove_admin

        remove_member: list[str] | str | Unset
        if isinstance(self.remove_member, Unset):
            remove_member = UNSET
        elif isinstance(self.remove_member, list):
            remove_member = self.remove_member

        else:
            remove_member = self.remove_member

        delete_backtest: list[str] | str | Unset
        if isinstance(self.delete_backtest, Unset):
            delete_backtest = UNSET
        elif isinstance(self.delete_backtest, list):
            delete_backtest = self.delete_backtest

        else:
            delete_backtest = self.delete_backtest

        details: dict[str, Any] | Unset = UNSET
        if not isinstance(self.details, Unset):
            details = self.details.to_dict()

        defaults: dict[str, Any] | Unset = UNSET
        if not isinstance(self.defaults, Unset):
            defaults = self.defaults.to_dict()

        factsheet_settings: dict[str, Any] | Unset = UNSET
        if not isinstance(self.factsheet_settings, Unset):
            factsheet_settings = self.factsheet_settings.to_dict()

        add_entity = self.add_entity

        remove_entity = self.remove_entity

        integration: dict[str, Any] | Unset = UNSET
        if not isinstance(self.integration, Unset):
            integration = self.integration.to_dict()

        remove_integration = self.remove_integration

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if make_admin is not UNSET:
            field_dict["make_admin"] = make_admin
        if remove_admin is not UNSET:
            field_dict["remove_admin"] = remove_admin
        if remove_member is not UNSET:
            field_dict["remove_member"] = remove_member
        if delete_backtest is not UNSET:
            field_dict["delete_backtest"] = delete_backtest
        if details is not UNSET:
            field_dict["details"] = details
        if defaults is not UNSET:
            field_dict["defaults"] = defaults
        if factsheet_settings is not UNSET:
            field_dict["factsheet_settings"] = factsheet_settings
        if add_entity is not UNSET:
            field_dict["add_entity"] = add_entity
        if remove_entity is not UNSET:
            field_dict["remove_entity"] = remove_entity
        if integration is not UNSET:
            field_dict["integration"] = integration
        if remove_integration is not UNSET:
            field_dict["remove_integration"] = remove_integration

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.patch_team_body_defaults import PatchTeamBodyDefaults
        from ..models.patch_team_body_details import PatchTeamBodyDetails
        from ..models.patch_team_body_factsheet_settings import (
            PatchTeamBodyFactsheetSettings,
        )
        from ..models.patch_team_body_integration import PatchTeamBodyIntegration

        d = dict(src_dict)

        def _parse_make_admin(data: object) -> list[str] | str | Unset:
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                make_admin_type_1 = cast(list[str], data)

                return make_admin_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | str | Unset, data)

        make_admin = _parse_make_admin(d.pop("make_admin", UNSET))

        def _parse_remove_admin(data: object) -> list[str] | str | Unset:
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                remove_admin_type_1 = cast(list[str], data)

                return remove_admin_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | str | Unset, data)

        remove_admin = _parse_remove_admin(d.pop("remove_admin", UNSET))

        def _parse_remove_member(data: object) -> list[str] | str | Unset:
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                remove_member_type_1 = cast(list[str], data)

                return remove_member_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | str | Unset, data)

        remove_member = _parse_remove_member(d.pop("remove_member", UNSET))

        def _parse_delete_backtest(data: object) -> list[str] | str | Unset:
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                delete_backtest_type_1 = cast(list[str], data)

                return delete_backtest_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | str | Unset, data)

        delete_backtest = _parse_delete_backtest(d.pop("delete_backtest", UNSET))

        _details = d.pop("details", UNSET)
        details: PatchTeamBodyDetails | Unset
        if isinstance(_details, Unset):
            details = UNSET
        else:
            details = PatchTeamBodyDetails.from_dict(_details)

        _defaults = d.pop("defaults", UNSET)
        defaults: PatchTeamBodyDefaults | Unset
        if isinstance(_defaults, Unset):
            defaults = UNSET
        else:
            defaults = PatchTeamBodyDefaults.from_dict(_defaults)

        _factsheet_settings = d.pop("factsheet_settings", UNSET)
        factsheet_settings: PatchTeamBodyFactsheetSettings | Unset
        if isinstance(_factsheet_settings, Unset):
            factsheet_settings = UNSET
        else:
            factsheet_settings = PatchTeamBodyFactsheetSettings.from_dict(
                _factsheet_settings
            )

        add_entity = d.pop("add_entity", UNSET)

        remove_entity = d.pop("remove_entity", UNSET)

        _integration = d.pop("integration", UNSET)
        integration: PatchTeamBodyIntegration | Unset
        if isinstance(_integration, Unset):
            integration = UNSET
        else:
            integration = PatchTeamBodyIntegration.from_dict(_integration)

        remove_integration = d.pop("remove_integration", UNSET)

        patch_team_body = cls(
            make_admin=make_admin,
            remove_admin=remove_admin,
            remove_member=remove_member,
            delete_backtest=delete_backtest,
            details=details,
            defaults=defaults,
            factsheet_settings=factsheet_settings,
            add_entity=add_entity,
            remove_entity=remove_entity,
            integration=integration,
            remove_integration=remove_integration,
        )

        patch_team_body.additional_properties = d
        return patch_team_body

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
