from fastapi import APIRouter, HTTPException # type: ignore
from pydantic import BaseModel # type: ignore

from ..infrastructure.repository import HabitRepository
from ..infrastructure.event_publisher import EventPublisher
from ..domain.habit import Habit
from ..domain.events import DailyGoalReached

router = APIRouter()
repo = HabitRepository()
publisher = EventPublisher()


class CreateHabitRequest(BaseModel):
    id: int
    name: str


class AssignGoalRequest(BaseModel):
    daily_goal: int


class AddWaterRequest(BaseModel):
    amount: int


@router.post("/habits")
def create_habit(body: CreateHabitRequest):
    habit = Habit.create(habit_id=body.id, name=body.name)
    repo.save(habit)
    return {"status": "created", "id": habit.id}


@router.post("/habits/{habit_id}/goal")
def assign_goal(habit_id: int, body: AssignGoalRequest):
    habit = repo.get(habit_id)
    if habit is None:
        raise HTTPException(status_code=404, detail="Habit not found")
    habit.assign_goal(body.daily_goal)
    repo.save(habit)
    return {"status": "goal_assigned", "id": habit.id, "daily_goal": habit.daily_goal}


@router.post("/habits/{habit_id}/water")
def add_water(habit_id: int, body: AddWaterRequest):
    habit = repo.get(habit_id)
    if habit is None:
        raise HTTPException(status_code=404, detail="Habit not found")
    habit.add_water(body.amount)
    repo.save(habit)

    for event in habit.events:
        if isinstance(event, DailyGoalReached):
            publisher.publish(
                "DailyGoalReached",
                {
                    "habit_id": event.habit_id,
                    "daily_goal": event.daily_goal,
                    "total": event.total,
                },
            )
    habit.events.clear()

    return {"status": "water_added", "id": habit.id, "total_water": habit.total_water}


@router.get("/habits/{habit_id}")
def get_habit(habit_id: int):
    habit = repo.get(habit_id)
    if habit is None:
        raise HTTPException(status_code=404, detail="Habit not found")
    return {
        "id": habit.id,
        "name": habit.name,
        "daily_goal": habit.daily_goal,
        "total_water": habit.total_water,
    }
