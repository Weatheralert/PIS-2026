from dataclasses import dataclass
from typing import Dict, Optional


@dataclass
class HabitView:
    id: int
    name: str
    daily_goal: int | None
    progress: int
    goal_completed: bool


class HabitViewRepository:
    def __init__(self) -> None:
        self._storage: Dict[int, HabitView] = {}

    def upsert(self, view: HabitView) -> None:
        self._storage[view.id] = view

    def get(self, habit_id: int) -> Optional[HabitView]:
        return self._storage.get(habit_id)
