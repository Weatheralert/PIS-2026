import pytest # type: ignore
from datetime import datetime, timedelta

from domain.models.habit import Habit
from domain.models.water_entry import WaterEntry
from domain.models.daily_goal import DailyGoal

from domain.value_objects.water_volume import WaterVolume
from domain.value_objects.goal_value import GoalValue

from domain.exceptions.domain_exception import DomainException


# -----------------------------
# 1. Нельзя логировать воду без цели
# -----------------------------
def test_log_water_without_goal_raises():
    habit = Habit()
    entry = WaterEntry(volume_ml=200, timestamp=datetime.now())

    with pytest.raises(DomainException):
        habit.log_water(entry)


# -----------------------------
# 2. Объём воды должен быть > 0
# -----------------------------
def test_water_volume_must_be_positive():
    with pytest.raises(DomainException):
        WaterEntry(volume_ml=0, timestamp=datetime.now())


# -----------------------------
# 3. Объём воды ≤ 2000 мл
# -----------------------------
def test_water_volume_cannot_exceed_limit():
    with pytest.raises(DomainException):
        WaterVolume(3000)


# -----------------------------
# 4. Timestamp не может быть в будущем
# -----------------------------
def test_timestamp_cannot_be_in_future():
    future = datetime.now() + timedelta(hours=1)

    with pytest.raises(DomainException):
        WaterEntry(volume_ml=200, timestamp=future)


# -----------------------------
# 5. Цель должна быть 200–5000 мл
# -----------------------------
def test_goal_value_must_be_in_range():
    with pytest.raises(DomainException):
        GoalValue(100)  # меньше минимума

    with pytest.raises(DomainException):
        GoalValue(6000)  # больше максимума


# -----------------------------
# 6. Нельзя обновить цель на недопустимое значение
# -----------------------------
def test_update_goal_invalid_value():
    goal = DailyGoal(2000)

    with pytest.raises(DomainException):
        goal.update_goal(50)


# -----------------------------
# 7. Дневная цель считается достигнутой
# -----------------------------
def test_goal_reached():
    habit = Habit()
    habit.set_daily_goal(DailyGoal(500))

    habit.log_water(WaterEntry(300, datetime.now()))
    habit.log_water(WaterEntry(300, datetime.now()))

    assert habit.is_goal_reached() is True
