from typing import Dict, Optional
from ..domain.sleep_entry import SleepEntry


class SleepRepository:
    def __init__(self) -> None:
        self._storage: Dict[int, SleepEntry] = {}

    def save(self, entry: SleepEntry) -> None:
        self._storage[entry.id] = entry

    def get(self, sleep_id: int) -> Optional[SleepEntry]:
        return self._storage.get(sleep_id)

    def delete(self, sleep_id: int) -> None:
        self._storage.pop(sleep_id, None)

    def list_all(self) -> list[SleepEntry]:
        return list(self._storage.values())
