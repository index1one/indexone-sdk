from enum import StrEnum


class SimulateWorkflowResponse200Status(StrEnum):
    RUNNING = "running"

    def __str__(self) -> str:
        return str(self.value)
