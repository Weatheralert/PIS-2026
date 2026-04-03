from dataclasses import dataclass, field
from typing import List
from datetime import datetime


@dataclass
class SleepQualityCalculated:
    sleep_id: int
    quality: str


@dataclass
class SleepEntry:
    id: int
    started_at: datetime
    ended_at: datetime
    quality: str | None = None
    events: List[object] = field(default_factory=list)

    def calculate_quality(self) -> None:
        duration = (self.ended_at - self.started_at).total_seconds() / 3600
        if duration < 5:
            self.quality = "bad"
        elif duration < 7:
            self.quality = "normal"
        else:
            self.quality = "good"
        self.events.append(SleepQualityCalculated(sleep_id=self.id, quality=self.quality))
