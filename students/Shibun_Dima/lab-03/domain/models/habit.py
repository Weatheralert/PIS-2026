from typing import List
from uuid import UUID, uuid4
from .daily_goal import DailyGoal
from .water_entry import WaterEntry
from domain.exceptions.domain_exception import DomainException


class Habit:
    def __init__(self, habit_id: UUID | None = None):
        self.id = habit_id or uuid4()
        self._daily_goal: DailyGoal | None = None
        self._water_entries: List[WaterEntry] = []

    # -----------------------------
    # Равенство только по ID
    # -----------------------------
    def __eq__(self, other):
        return isinstance(other, Habit) and self.id == other.id

    # -----------------------------
    # Бизнес-методы
    # -----------------------------

    def set_daily_goal(self, goal: DailyGoal):
        if goal is None:
            raise DomainException("Goal cannot be None")
        self._daily_goal = goal

    def log_water(self, entry: WaterEntry):
        if self._daily_goal is None:
            raise DomainException("Cannot log water without a daily goal")

        # Инвариант агрегата: запись должна быть валидной
        if entry.volume_ml <= 0:
            raise DomainException("Water volume must be positive")

        self._water_entries.append(entry)

    def get_total_water(self) -> int:
        return sum(e.volume_ml for e in self._water_entries)

    def is_goal_reached(self) -> bool:
        if self._daily_goal is None:
            return False
        return self.get_total_water() >= self._daily_goal.goal_ml
