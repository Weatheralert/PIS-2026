from application.command.create_habit_command import CreateHabitCommand
from infrastructure.habit_repository import HabitRepository # type: ignore
from infrastructure.event_publisher import EventPublisher # type: ignore
from domain.models.habit import Habit # type: ignore


class CreateHabitHandler:

    def __init__(self, repository: HabitRepository, publisher: EventPublisher):
        self._repository = repository
        self._publisher = publisher

    def handle(self, command: CreateHabitCommand) -> None:
        habit = Habit.create(
            habit_id=command.habit_id,
            name=command.name
        )

        self._repository.save(habit)
        self._publisher.publish(habit.pull_events())
