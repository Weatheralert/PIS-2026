from dataclasses import dataclass
from uuid import UUID


@dataclass(frozen=True)
class SetDailyWaterGoalCommand:
    habit_id: UUID
    goal_ml: int

    def __post_init__(self):
        if self.goal_ml <= 0:
            raise ValueError("Goal must be positive")
