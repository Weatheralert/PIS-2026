from fastapi import APIRouter, HTTPException # type: ignore
from pydantic import BaseModel # type: ignore
from datetime import datetime

from ..infrastructure.repository import SleepRepository
from ..infrastructure.event_publisher import EventPublisher
from ..domain.sleep_entry import SleepEntry, SleepQualityCalculated

router = APIRouter()
repo = SleepRepository()
publisher = EventPublisher()


class CreateSleepRequest(BaseModel):
    id: int
    started_at: datetime
    ended_at: datetime


@router.post("/sleep")
def create_sleep(body: CreateSleepRequest):
    entry = SleepEntry(
        id=body.id,
        started_at=body.started_at,
        ended_at=body.ended_at,
    )
    entry.calculate_quality()
    repo.save(entry)

    for event in entry.events:
        if isinstance(event, SleepQualityCalculated):
            publisher.publish(
                "SleepQualityCalculated",
                {"sleep_id": event.sleep_id, "quality": event.quality},
            )
    entry.events.clear()

    return {"status": "created", "id": entry.id, "quality": entry.quality}


@router.get("/sleep/{sleep_id}")
def get_sleep(sleep_id: int):
    entry = repo.get(sleep_id)
    if entry is None:
        raise HTTPException(status_code=404, detail="Sleep entry not found")
    return {
        "id": entry.id,
        "started_at": entry.started_at,
        "ended_at": entry.ended_at,
        "quality": entry.quality,
    }


@router.delete("/sleep/{sleep_id}")
def delete_sleep(sleep_id: int):
    repo.delete(sleep_id)
    return {"status": "deleted", "id": sleep_id}
