from dataclasses import dataclass


@dataclass(frozen=True)
class DailyGoalReadDTO:
    goal_ml: int
