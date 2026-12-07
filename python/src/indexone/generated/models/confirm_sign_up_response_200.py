from enum import StrEnum


class ConfirmSignUpResponse200(StrEnum):
    SUCCESS = "success"

    def __str__(self) -> str:
        return str(self.value)
