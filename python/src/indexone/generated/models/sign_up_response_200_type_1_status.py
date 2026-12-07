from enum import StrEnum


class SignUpResponse200Type1Status(StrEnum):
    UNCONFIRMED = "unconfirmed"

    def __str__(self) -> str:
        return str(self.value)
