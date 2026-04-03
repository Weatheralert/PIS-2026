from unittest.mock import Mock
from lab_04.application.use_cases import ( # type: ignore
    CreateHabit,
    AddWaterEntry,
    AssignDailyGoal,
    GetHabit,
)
from lab_04.application.dto import HabitDTO, WaterEntryDTO, DailyGoalDTO # type: ignore


def test_create_habit_calls_repo_save():
    repo = Mock()
    use_case = CreateHabit(repo)

    dto = HabitDTO(name="Пить воду")
    use_case.execute(dto)

    repo.save.assert_called_once()


def test_add_water_entry_calls_repo_and_habit():
    repo = Mock()
    habit = Mock()
    repo.get.return_value = habit

    use_case = AddWaterEntry(repo)
    dto = WaterEntryDTO(habit_id=1, amount=500)

    use_case.execute(dto)

    habit.add_entry.assert_called_once()
    repo.save.assert_called_once()


def test_assign_daily_goal_calls_habit():
    repo = Mock()
    habit = Mock()
    repo.get.return_value = habit

    use_case = AssignDailyGoal(repo)
    dto = DailyGoalDTO(habit_id=1, amount=2000)

    use_case.execute(dto)

    habit.assign_goal.assert_called_once()


def test_get_habit_returns_dto():
    repo = Mock()
    habit = Mock()
    habit.name = "Пить воду"
    habit.current_progress = 500

    repo.get.return_value = habit

    use_case = GetHabit(repo)
    result = use_case.execute(1)

    assert result.name == "Пить воду"
    assert result.progress == 500
