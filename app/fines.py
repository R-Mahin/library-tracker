from abc import ABC, abstractmethod


# Strategy interface for calculating overdue fines
class FineStrategy(ABC):
    @abstractmethod
    def calculate(self, days_late: int) -> int:
        """Calculate the fine amount from the number of days past the due date."""


# Fine strategy that charges zero fine regardless of days late
class NoFine(FineStrategy):
    def calculate(self, days_late: int) -> int:
        """Return 0 fine for all returns."""
        return 0


# Fine strategy that charges a fixed taka rate per day past the due date
class PerDayFine(FineStrategy):
    def __init__(self, rate: int = 3) -> None:
        """Initialize the per-day fine rate (default: 3 taka/day)."""
        self.rate = rate

    def calculate(self, days_late: int) -> int:
        """Return 0 if not late, otherwise days_late multiplied by rate."""
        if days_late <= 0:
            return 0
        return days_late * self.rate


# Factory method to create a FineStrategy instance from a config name
def get_fine_strategy(name: str) -> FineStrategy:
    """Return a FineStrategy object matching the given strategy name."""
    strategies = {
        "per_day": PerDayFine,
        "none": NoFine,
    }
    if name not in strategies:
        raise ValueError(f"Unknown fine strategy: {name}")
    return strategies[name]()
