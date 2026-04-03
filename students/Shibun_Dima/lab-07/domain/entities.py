from dataclasses import dataclass, field
from typing import List
from .events import HabitCreated, WaterAdded, GoalAssigned, GoalCompleted


@dataclass
class Habit:
    id: int
    name: str
    daily_goal: int | None = None
    progress: int = 0
    events: List[object] = field(default_factory=list)

    @classmethod
    def create(cls, id: int, name: str) -> "Habit":
        habit = cls(id=id, name=name)
        habit.events.append(HabitCreated(habit_id=id, name=name))
        return habit

    def assign_goal(self, amount: int) -> None:
        if amount <= 0:
            raise ValueError("Goal must be positive")
        self.daily_goal = amount
        self.events.append(GoalAssigned(habit_id=self.id, amount=amount))

    def add_water(self, amount: int) -> None:
        if amount <= 0:
            raise ValueError("Amount must be positive")
        self.progress += amount
        self.events.append(WaterAdded(habit_id=self.id, amount=amount))
        if self.daily_goal is not None and self.progress >= self.daily_goal:
            self.events.append(GoalCompleted(habit_id=self.id))
