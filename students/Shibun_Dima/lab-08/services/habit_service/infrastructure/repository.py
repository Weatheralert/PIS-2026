from typing import Dict, Optional
from ..domain.habit import Habit


class HabitRepository:
    def __init__(self) -> None:
        self._storage: Dict[int, Habit] = {}

    def save(self, habit: Habit) -> None:
        self._storage[habit.id] = habit

    def get(self, habit_id: int) -> Optional[Habit]:
        return self._storage.get(habit_id)
