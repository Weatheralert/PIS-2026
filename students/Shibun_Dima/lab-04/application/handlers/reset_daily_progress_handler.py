from application.command.reset_daily_progress_command import ResetDailyProgressCommand
from infrastructure.habit_repository import HabitRepository # type: ignore
from infrastructure.event_publisher import EventPublisher # type: ignore


class ResetDailyProgressHandler:

    def __init__(self, repository: HabitRepository, publisher: EventPublisher):
        self._repository = repository
        self._publisher = publisher

    def handle(self, command: ResetDailyProgressCommand) -> None:
        habit = self._repository.get_by_id(command.habit_id)

        habit.reset_daily_progress()

        self._repository.save(habit)
        self._publisher.publish(habit.pull_events())
