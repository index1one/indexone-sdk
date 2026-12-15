from enum import StrEnum


class TeamBillingBodyPlan(StrEnum):
    PROFESSIONAL = "professional"
    RESEARCH = "research"

    def __str__(self) -> str:
        return str(self.value)
