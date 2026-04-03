from domain.exceptions.domain_exception import DomainException


class WaterVolume:
    __slots__ = ("_ml",)

    MIN = 1
    MAX = 2000

    def __init__(self, ml: int):
        if ml < self.MIN:
            raise DomainException("Water volume must be positive")
        if ml > self.MAX:
            raise DomainException(f"Single water entry cannot exceed {self.MAX} ml")

        self._ml = ml

    @property
    def ml(self) -> int:
        return self._ml

    def __eq__(self, other):
        return isinstance(other, WaterVolume) and self._ml == other._ml

    def __repr__(self):
        return f"WaterVolume({self._ml} ml)"
