from enum import StrEnum


class QueryTableTable(StrEnum):
    DELIVERIES = "deliveries"
    INDEX_CORPORATE_ACTIONS = "index-corporate-actions"
    INDEX_HOLDINGS = "index-holdings"
    INDEX_PARAMETERS = "index-parameters"
    INDEX_UNIVERSES = "index-universes"
    INDEX_VALUES_EOD = "index-values-eod"
    INDEX_WEIGHTINGS = "index-weightings"

    def __str__(self) -> str:
        return str(self.value)
