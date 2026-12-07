from enum import StrEnum


class CreateWorkflowResponse202Stage(StrEnum):
    PENDING = "pending"

    def __str__(self) -> str:
        return str(self.value)
