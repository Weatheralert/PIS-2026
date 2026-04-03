from dataclasses import dataclass


@dataclass(frozen=True)
class DailyProgressReadDTO:
    consumed_ml: int
    goal_ml: int
    percent: float
