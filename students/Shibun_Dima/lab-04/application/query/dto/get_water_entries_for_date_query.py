from dataclasses import dataclass
from uuid import UUID
from datetime import date


@dataclass(frozen=True)
class GetWaterEntriesForDateQuery:
    habit_id: UUID
    day: date

    def __post_init__(self):
        if not isinstance(self.habit_id, UUID):
            raise ValueError("Invalid habit_id")
        if not isinstance(self.day, date):
            raise ValueError("day must be a date")
