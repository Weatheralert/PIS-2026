from dataclasses import dataclass
from uuid import UUID


@dataclass(frozen=True)
class CreateHabitCommand:
    habit_id: UUID
    name: str

    def __post_init__(self):
        if not self.name or not self.name.strip():
            raise ValueError("Habit name cannot be blank")
