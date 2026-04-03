import pytest # type: ignore
from httpx import AsyncClient
from lab_05.infrastructure.api import app # type: ignore
from lab_05.infrastructure.db import init_db # type: ignore


@pytest.mark.asyncio
async def test_full_user_flow():
    await init_db()

    async with AsyncClient(app=app, base_url="http://test") as ac: # type: ignore

        # 1. Создать привычку
        r = await ac.post("/api/habits", json={"name": "Пить воду"})
        habit_id = r.json()["id"]

        # 2. Установить цель
        await ac.post(f"/api/habits/{habit_id}/goal", json={"amount": 2000})

        # 3. Добавить записи воды
        await ac.post(f"/api/habits/{habit_id}/water", json={"amount": 500})
        await ac.post(f"/api/habits/{habit_id}/water", json={"amount": 1500})

        # 4. Проверить прогресс
        r = await ac.get(f"/api/habits/{habit_id}")
        data = r.json()

        assert data["progress"] == 2000
        assert data["goal_completed"] is True
