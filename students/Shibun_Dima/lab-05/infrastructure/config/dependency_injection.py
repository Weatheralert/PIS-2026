from infrastructure.adapter.out.habit_repository_impl import HabitRepositoryImpl
from infrastructure.adapter.out.event_publisher_impl import EventPublisherImpl # type: ignore
from application.service.habit_service import HabitService # type: ignore
from infrastructure.config.database import SessionLocal

def get_habit_repository():
    return HabitRepositoryImpl(SessionLocal)

def get_event_publisher():
    return EventPublisherImpl()

def get_habit_service():
    return HabitService(
        create_habit_handler = ...,   # если у тебя хендлеры
        set_daily_goal_handler = ...,
        log_water_handler = ...,
        update_daily_goal_handler = ...,
        reset_daily_progress_handler = ...,
        get_habit_by_id_handler = ...,
        get_daily_goal_handler = ...,
        get_water_entries_for_date_handler = ...,
        get_daily_progress_handler = ...
    )
