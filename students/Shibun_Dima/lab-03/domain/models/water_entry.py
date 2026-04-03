from uuid import UUID, uuid4
from datetime import datetime
from domain.exceptions.domain_exception import DomainException


class WaterEntry:
    def __init__(self, volume_ml: int, timestamp: datetime, entry_id: UUID | None = None):
        if volume_ml <= 0:
            raise DomainException("Water volume must be > 0")

        if timestamp > datetime.now():
            raise DomainException("Timestamp cannot be in the future")

        self.id = entry_id or uuid4()
        self.volume_ml = volume_ml
        self.timestamp = timestamp

    def __eq__(self, other):
        return isinstance(other, WaterEntry) and self.id == other.id
