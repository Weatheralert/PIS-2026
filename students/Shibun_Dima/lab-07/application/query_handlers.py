from lab_07.application.queries import GetHabitViewQuery # type: ignore 
from lab_07.infrastructure.read_repository import HabitViewRepository, HabitView  # type: ignore 


class HabitQueryHandler:
    def __init__(self, repo: HabitViewRepository) -> None:
        self.repo = repo

    def handle_get(self, query: GetHabitViewQuery) -> HabitView | None:
        return self.repo.get(query.id)
