from application.query.dto.get_daily_progress_query import GetDailyProgressQuery
from application.query.dto.read.daily_progress_read_dto import DailyProgressReadDTO
from infrastructure.habit_repository import HabitRepository # type: ignore


class GetDailyProgressHandler:

    def __init__(self, repository: HabitRepository):
        self._repository = repository

    def handle(self, query: GetDailyProgressQuery) -> DailyProgressReadDTO:
        habit = self._repository.get_by_id(query.habit_id)

        consumed = habit.get_consumed_for_date(query.day)
        goal = habit.daily_goal.ml
        percent = consumed / goal * 100 if goal > 0 else 0

        return DailyProgressReadDTO(
            consumed_ml=consumed,
            goal_ml=goal,
            percent=percent
        )
