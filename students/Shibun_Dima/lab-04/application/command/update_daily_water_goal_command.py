from dataclasses import dataclass
from uuid import UUID


@dataclass(frozen=True)
class UpdateDailyWaterGoalCommand:
    habit_id: UUID
    new_goal_ml: int

    def __post_init__(self):
        if self.new_goal_ml <= 0:
            raise ValueError("Goal must be positive")
