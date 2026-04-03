from domain.exceptions.domain_exception import DomainException


class GoalValue:
    __slots__ = ("_value",)

    MIN = 200
    MAX = 5000

    def __init__(self, value: int):
        if value < self.MIN:
            raise DomainException(f"Goal must be at least {self.MIN} ml")
        if value > self.MAX:
            raise DomainException(f"Goal cannot exceed {self.MAX} ml")

        self._value = value

    @property
    def value(self) -> int:
        return self._value

    def __eq__(self, other):
        return isinstance(other, GoalValue) and self._value == other._value

    def __repr__(self):
        return f"GoalValue({self._value} ml)"
