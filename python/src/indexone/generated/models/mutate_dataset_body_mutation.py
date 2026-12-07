from enum import StrEnum


class MutateDatasetBodyMutation(StrEnum):
    APPEND = "append"
    DELETE = "delete"
    REPLACE = "replace"

    def __str__(self) -> str:
        return str(self.value)
