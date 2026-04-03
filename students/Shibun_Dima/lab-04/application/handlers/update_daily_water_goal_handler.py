from application.command.update_daily_water_goal_command import UpdateDailyWaterGoalCommand
from infrastructure.habit_repository import HabitRepository # type: ignore
from infrastructure.event_publisher import EventPublisher # type: ignore


class UpdateDailyWaterGoalHandler:

    def __init__(self, repository: HabitRepository, publisher: EventPublisher):
        self._repository = repository
        self._publisher = publisher

    def handle(self, command: UpdateDailyWaterGoalCommand) -> None:
        habit = self._repository.get_by_id(command.habit_id)

        habit.update_daily_goal(command.new_goal_ml)

        self._repository.save(habit)
        self._publisher.publish(habit.pull_events())
