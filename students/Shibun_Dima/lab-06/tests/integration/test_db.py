from lab_05.infrastructure.db import SessionLocal # type: ignore
from lab_05.infrastructure.repository import HabitRepository # type: ignore
from lab_03.domain.entities import Habit # type: ignore


def test_repository_save_and_get():
    session = SessionLocal()
    repo = HabitRepository(session)

    habit = Habit(name="Пить воду")
    repo.save(habit)

    loaded = repo.get(habit.id)

    assert loaded.name == "Пить воду"
