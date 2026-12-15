from enum import StrEnum


class TeamBillingBodyAction(StrEnum):
    CANCEL = "cancel"
    CHANGE_PLAN = "change_plan"
    CHECKOUT = "checkout"
    PORTAL = "portal"
    RESUME = "resume"
    SUBSCRIBE = "subscribe"

    def __str__(self) -> str:
        return str(self.value)
