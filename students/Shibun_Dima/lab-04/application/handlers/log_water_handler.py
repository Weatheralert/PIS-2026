from application.command.log_water_command import LogWaterCommand
from infrastructure.habit_repository import HabitRepository # type: ignore
from infrastructure.event_publisher import EventPublisher # type: ignore


class LogWaterHandler:

    def __init__(self, repository: HabitRepository, publisher: EventPublisher):
        self._repository = repository
        self._publisher = publisher

    def handle(self, command: LogWaterCommand) -> None:
        habit = self._repository.get_by_id(command.habit_id)

        habit.log_water(
            volume_ml=command.volume_ml,
            timestamp=command.timestamp
        )

        self._repository.save(habit)
        self._publisher.publish(habit.pull_events())
