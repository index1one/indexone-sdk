from enum import StrEnum


class ResendConfirmationCodeResponse200Status(StrEnum):
    SENT = "sent"

    def __str__(self) -> str:
        return str(self.value)
