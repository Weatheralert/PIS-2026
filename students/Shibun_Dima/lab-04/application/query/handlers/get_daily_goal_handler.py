from application.query.dto.get_daily_goal_query import GetDailyGoalQuery
from application.query.dto.read.daily_goal_read_dto import DailyGoalReadDTO
from infrastructure.habit_repository import HabitRepository # type: ignore


class GetDailyGoalHandler:

    def __init__(self, repository: HabitRepository):
        self._repository = repository

    def handle(self, query: GetDailyGoalQuery) -> DailyGoalReadDTO:
        habit = self._repository.get_by_id(query.habit_id)

        return DailyGoalReadDTO(
            goal_ml=habit.daily_goal.ml
        )
