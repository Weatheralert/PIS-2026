import pytest # type: ignore
from httpx import AsyncClient
from lab_05.infrastructure.api import app # type: ignore
from lab_05.infrastructure.db import init_db # type: ignore


@pytest.mark.asyncio
async def test_create_habit_and_get():
    await init_db()

    async with AsyncClient(app=app, base_url="http://test") as ac:
        r = await ac.post("/api/habits", json={"name": "Пить воду"})
        assert r.status_code == 200

        habit_id = r.json()["id"]

        r = await ac.get(f"/api/habits/{habit_id}")
        assert r.status_code == 200
        assert r.json()["name"] == "Пить воду"
