from dataclasses import dataclass


@dataclass
class HabitCreated:
    habit_id: int
    name: str


@dataclass
class GoalAssigned:
    habit_id: int
    amount: int


@dataclass
class WaterAdded:
    habit_id: int
    amount: int


@dataclass
class GoalCompleted:
    habit_id: int
