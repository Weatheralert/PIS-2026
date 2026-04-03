from dataclasses import dataclass
from uuid import UUID
from datetime import datetime


@dataclass(frozen=True)
class LogWaterCommand:
    habit_id: UUID
    volume_ml: int
    timestamp: datetime

    def __post_init__(self):
        if self.volume_ml <= 0:
            raise ValueError("Water volume must be positive")
        if not isinstance(self.timestamp, datetime):
            raise ValueError("timestamp must be a datetime")
