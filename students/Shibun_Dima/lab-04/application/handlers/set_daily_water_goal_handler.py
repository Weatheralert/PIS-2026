from application.command.set_daily_water_goal_command import SetDailyWaterGoalCommand
from infrastructure.habit_repository import HabitRepository # type: ignore
from infrastructure.event_publisher import EventPublisher # type: ignore


class SetDailyWaterGoalHandler:

    def __init__(self, repository: HabitRepository, publisher: EventPublisher):
        self._repository = repository
        self._publisher = publisher

    def handle(self, command: SetDailyWaterGoalCommand) -> None:
        habit = self._repository.get_by_id(command.habit_id)

        habit.set_daily_goal(command.goal_ml)

        self._repository.save(habit)
        self._publisher.publish(habit.pull_events())
