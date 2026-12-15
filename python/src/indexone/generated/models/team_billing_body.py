from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.team_billing_body_action import TeamBillingBodyAction
from ..models.team_billing_body_interval import TeamBillingBodyInterval
from ..models.team_billing_body_plan import TeamBillingBodyPlan
from ..types import UNSET, Unset

T = TypeVar("T", bound="TeamBillingBody")


@_attrs_define
class TeamBillingBody:
    """
    Attributes:
        action (TeamBillingBodyAction):
        plan (TeamBillingBodyPlan | Unset): For `subscribe`, `checkout` and `change_plan`.
        interval (TeamBillingBodyInterval | Unset): For `checkout` and `change_plan`. `subscribe` is monthly. Default:
            TeamBillingBodyInterval.MONTH.
        shared_payment_token (str | Unset): For `subscribe`: a Shared Payment Token (`spt_...`) granted to Index One for
            at least the plan's price. Approved monthly, it renews; approved one time, it buys one month.
    """

    action: TeamBillingBodyAction
    plan: TeamBillingBodyPlan | Unset = UNSET
    interval: TeamBillingBodyInterval | Unset = TeamBillingBodyInterval.MONTH
    shared_payment_token: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        action = self.action.value

        plan: str | Unset = UNSET
        if not isinstance(self.plan, Unset):
            plan = self.plan.value

        interval: str | Unset = UNSET
        if not isinstance(self.interval, Unset):
            interval = self.interval.value

        shared_payment_token = self.shared_payment_token

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "action": action,
            }
        )
        if plan is not UNSET:
            field_dict["plan"] = plan
        if interval is not UNSET:
            field_dict["interval"] = interval
        if shared_payment_token is not UNSET:
            field_dict["shared_payment_token"] = shared_payment_token

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        action = TeamBillingBodyAction(d.pop("action"))

        _plan = d.pop("plan", UNSET)
        plan: TeamBillingBodyPlan | Unset
        if isinstance(_plan, Unset):
            plan = UNSET
        else:
            plan = TeamBillingBodyPlan(_plan)

        _interval = d.pop("interval", UNSET)
        interval: TeamBillingBodyInterval | Unset
        if isinstance(_interval, Unset):
            interval = UNSET
        else:
            interval = TeamBillingBodyInterval(_interval)

        shared_payment_token = d.pop("shared_payment_token", UNSET)

        team_billing_body = cls(
            action=action,
            plan=plan,
            interval=interval,
            shared_payment_token=shared_payment_token,
        )

        team_billing_body.additional_properties = d
        return team_billing_body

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
