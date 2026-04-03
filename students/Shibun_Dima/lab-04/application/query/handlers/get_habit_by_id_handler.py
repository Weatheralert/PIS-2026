from application.query.dto.get_habit_by_id_query import GetHabitByIdQuery
from application.query.dto.read.habit_read_dto import HabitReadDTO
from infrastructure.habit_repository import HabitRepository # type: ignore


class GetHabitByIdHandler:

    def __init__(self, repository: HabitRepository):
        self._repository = repository

    def handle(self, query: GetHabitByIdQuery) -> HabitReadDTO:
        habit = self._repository.get_by_id(query.habit_id)

        return HabitReadDTO(
            habit_id=habit.id,
            name=habit.name
        )
