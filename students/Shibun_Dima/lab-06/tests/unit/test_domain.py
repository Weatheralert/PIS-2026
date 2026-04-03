import pytest
from lab_03.domain.entities import Habit, DailyGoal, WaterEntry
from lab_03.domain.events import GoalCompleted


def test_create_habit():
    habit = Habit(name="Пить воду")
    assert habit.name == "Пить воду"
    assert habit.entries == []


def test_daily_goal_cannot_be_negative():
    with pytest.raises(ValueError):
        DailyGoal(amount=-100)


def test_add_water_entry_increases_progress():
    habit = Habit(name="Пить воду")
    habit.assign_goal(DailyGoal(amount=2000))

    habit.add_entry(WaterEntry(amount=500))

    assert habit.current_progress == 500


def test_goal_completed_event_generated():
    habit = Habit(name="Пить воду")
    habit.assign_goal(DailyGoal(amount=1000))

    habit.add_entry(WaterEntry(amount=1000))

    assert any(isinstance(e, GoalCompleted) for e in habit.events)


def test_water_entry_must_be_positive():
    with pytest.raises(ValueError):
        WaterEntry(amount=0)
