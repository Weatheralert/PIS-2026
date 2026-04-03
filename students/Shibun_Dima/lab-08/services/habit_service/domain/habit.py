from dataclasses import dataclass, field
from typing import List
from .events import HabitCreated, GoalAssigned, WaterAdded, DailyGoalReached


@dataclass
class Habit:
    id: int
    name: str
    daily_goal: int | None = None
    total_water: int = 0
    events: List[object] = field(default_factory=list)

    @classmethod
    def create(cls, habit_id: int, name: str) -> "Habit":
        habit = cls(id=habit_id, name=name)
        habit.events.append(HabitCreated(habit_id=habit_id, name=name))
        return habit

    def assign_goal(self, daily_goal: int) -> None:
        if daily_goal <= 0:
            raise ValueError("Daily goal must be positive")
        self.daily_goal = daily_goal
        self.events.append(GoalAssigned(habit_id=self.id, daily_goal=daily_goal))

    def add_water(self, amount: int) -> None:
        if amount <= 0:
            raise ValueError("Amount must be positive")
        self.total_water += amount
        self.events.append(WaterAdded(habit_id=self.id, amount=amount))
        if self.daily_goal is not None and self.total_water >= self.daily_goal:
            self.events.append(
                DailyGoalReached(
                    habit_id=self.id,
                    daily_goal=self.daily_goal,
                    total=self.total_water,
                )
            )
