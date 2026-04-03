from uuid import UUID, uuid4
from domain.exceptions.domain_exception import DomainException


class DailyGoal:
    MIN_GOAL = 200
    MAX_GOAL = 5000

    def __init__(self, goal_ml: int, goal_id: UUID | None = None):
        if goal_ml < self.MIN_GOAL:
            raise DomainException(f"Goal must be at least {self.MIN_GOAL} ml")

        if goal_ml > self.MAX_GOAL:
            raise DomainException(f"Goal cannot exceed {self.MAX_GOAL} ml")

        self.id = goal_id or uuid4()
        self.goal_ml = goal_ml

    def __eq__(self, other):
        return isinstance(other, DailyGoal) and self.id == other.id

    # Бизнес-метод
    def update_goal(self, new_value: int):
        if new_value < self.MIN_GOAL or new_value > self.MAX_GOAL:
            raise DomainException("Invalid goal value")
        self.goal_ml = new_value
