from enum import StrEnum


class CreateDeliveryBodyStage(StrEnum):
    DRAFT = "draft"
    LIVE = "live"

    def __str__(self) -> str:
        return str(self.value)
