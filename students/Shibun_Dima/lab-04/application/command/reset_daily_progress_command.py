from dataclasses import dataclass
from uuid import UUID


@dataclass(frozen=True)
class ResetDailyProgressCommand:
    habit_id: UUID

    def __post_init__(self):
        if not isinstance(self.habit_id, UUID):
            raise ValueError("Invalid habit_id")
