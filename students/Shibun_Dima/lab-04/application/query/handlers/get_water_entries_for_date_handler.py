from application.query.dto.get_water_entries_for_date_query import GetWaterEntriesForDateQuery
from application.query.dto.read.water_entry_read_dto import WaterEntryReadDTO
from infrastructure.habit_repository import HabitRepository # type: ignore


class GetWaterEntriesForDateHandler:

    def __init__(self, repository: HabitRepository):
        self._repository = repository

    def handle(self, query: GetWaterEntriesForDateQuery) -> list[WaterEntryReadDTO]:
        habit = self._repository.get_by_id(query.habit_id)

        entries = habit.get_entries_for_date(query.day)

        return [
            WaterEntryReadDTO(
                volume_ml=e.volume.ml,
                timestamp=e.timestamp.value
            )
            for e in entries
        ]
