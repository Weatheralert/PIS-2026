from dataclasses import dataclass


@dataclass
class HabitCreated:
    habit_id: int
    name: str


@dataclass
class GoalAssigned:
    habit_id: int
    daily_goal: int


@dataclass
class WaterAdded:
    habit_id: int
    amount: int


@dataclass
class DailyGoalReached:
    habit_id: int
    daily_goal: int
    total: int
