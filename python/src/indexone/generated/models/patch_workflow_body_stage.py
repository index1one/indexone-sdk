from enum import StrEnum


class PatchWorkflowBodyStage(StrEnum):
    LIVE = "live"
    STOPPED = "stopped"

    def __str__(self) -> str:
        return str(self.value)
