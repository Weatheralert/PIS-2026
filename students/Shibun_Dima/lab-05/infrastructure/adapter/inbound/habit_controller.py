from fastapi import APIRouter, Depends # type: ignore
from uuid import UUID

from application.service.habit_service import HabitService # type: ignore
from infrastructure.adapter.inbound.dto.create_habit_request import CreateHabitRequest
from infrastructure.adapter.inbound.dto.set_goal_request import SetGoalRequest
from infrastructure.adapter.inbound.dto.log_water_request import LogWaterRequest
from infrastructure.config.dependency_injection import get_habit_service

router = APIRouter(prefix="/api/habits", tags=["Habits"])


@router.post("")
def create_habit(
    request: CreateHabitRequest,
    service: HabitService = Depends(get_habit_service)
):
    habit_id = service.create_habit(request.name)
    return {"id": str(habit_id)}


@router.post("/{habit_id}/goal")
def set_daily_goal(
    habit_id: UUID,
    request: SetGoalRequest,
    service: HabitService = Depends(get_habit_service)
):
    service.set_daily_goal(habit_id, request.goal_ml)
    return {"status": "ok"}


@router.post("/{habit_id}/water")
def log_water(
    habit_id: UUID,
    request: LogWaterRequest,
    service: HabitService = Depends(get_habit_service)
):
    service.log_water(habit_id, request.volume_ml)
    return {"status": "ok"}


@router.get("/{habit_id}")
def get_habit(
    habit_id: UUID,
    service: HabitService = Depends(get_habit_service)
):
    return service.get_habit(habit_id)


@router.get("/{habit_id}/goal")
def get_daily_goal(
    habit_id: UUID,
    service: HabitService = Depends(get_habit_service)
):
    return service.get_daily_goal(habit_id)


@router.get("/{habit_id}/water")
def get_water_entries(
    habit_id: UUID,
    date: str,
    service: HabitService = Depends(get_habit_service)
):
    return service.get_water_entries_for_date(habit_id, date)


@router.get("/{habit_id}/progress")
def get_daily_progress(
    habit_id: UUID,
    date: str,
    service: HabitService = Depends(get_habit_service)
):
    return service.get_daily_progress(habit_id, date)
