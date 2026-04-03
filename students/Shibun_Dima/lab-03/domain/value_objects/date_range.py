from datetime import datetime
from domain.exceptions.domain_exception import DomainException


class DateRange:
    __slots__ = ("_start", "_end")

    def __init__(self, start: datetime, end: datetime):
        if start >= end:
            raise DomainException("Start must be earlier than end")

        self._start = start
        self._end = end

    @property
    def start(self) -> datetime:
        return self._start

    @property
    def end(self) -> datetime:
        return self._end

    def __eq__(self, other):
        return (
            isinstance(other, DateRange)
            and self._start == other._start
            and self._end == other._end
        )

    def __repr__(self):
        return f"DateRange({self._start} → {self._end})"
