from datetime import datetime
from domain.exceptions.domain_exception import DomainException


class Timestamp:
    __slots__ = ("_value",)

    def __init__(self, value: datetime):
        if value > datetime.now():
            raise DomainException("Timestamp cannot be in the future")
        self._value = value

    @property
    def value(self) -> datetime:
        return self._value

    def __eq__(self, other):
        return isinstance(other, Timestamp) and self._value == other._value

    def __repr__(self):
        return f"Timestamp({self._value.isoformat()})"
