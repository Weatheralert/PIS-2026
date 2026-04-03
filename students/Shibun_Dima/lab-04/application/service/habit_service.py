from application.command.create_habit_command import CreateHabitCommand
from application.command.set_daily_water_goal_command import SetDailyWaterGoalCommand
from application.command.log_water_command import LogWaterCommand
from application.command.update_daily_water_goal_command import UpdateDailyWaterGoalCommand
from application.command.reset_daily_progress_command import ResetDailyProgressCommand

from application.query.dto.get_habit_by_id_query import GetHabitByIdQuery
from application.query.dto.get_daily_goal_query import GetDailyGoalQuery
from application.query.dto.get_water_entries_for_date_query import GetWaterEntriesForDateQuery
from application.query.dto.get_daily_progress_query import GetDailyProgressQuery


class HabitService:

    def __init__(
        self,
        create_habit_handler,
        set_daily_goal_handler,
        log_water_handler,
        update_daily_goal_handler,
        reset_daily_progress_handler,
        get_habit_by_id_handler,
        get_daily_goal_handler,
        get_water_entries_for_date_handler,
        get_daily_progress_handler
    ):
        self._create_habit_handler = create_habit_handler
        self._set_daily_goal_handler = set_daily_goal_handler
        self._log_water_handler = log_water_handler
        self._update_daily_goal_handler = update_daily_goal_handler
        self._reset_daily_progress_handler = reset_daily_progress_handler

        self._get_habit_by_id_handler = get_habit_by_id_handler
        self._get_daily_goal_handler = get_daily_goal_handler
        self._get_water_entries_for_date_handler = get_water_entries_for_date_handler
        self._get_daily_progress_handler = get_daily_progress_handler

    # -------------------------
    # COMMANDS
    # -------------------------

    def create_habit(self, command: CreateHabitCommand) -> None:
        self._create_habit_handler.handle(command)

    def set_daily_goal(self, command: SetDailyWaterGoalCommand) -> None:
        self._set_daily_goal_handler.handle(command)

    def log_water(self, command: LogWaterCommand) -> None:
        self._log_water_handler.handle(command)

    def update_daily_goal(self, command: UpdateDailyWaterGoalCommand) -> None:
        self._update_daily_goal_handler.handle(command)

    def reset_daily_progress(self, command: ResetDailyProgressCommand) -> None:
        self._reset_daily_progress_handler.handle(command)

    # -------------------------
    # QUERIES
    # -------------------------

    def get_habit_by_id(self, query: GetHabitByIdQuery):
        return self._get_habit_by_id_handler.handle(query)

    def get_daily_goal(self, query: GetDailyGoalQuery):
        return self._get_daily_goal_handler.handle(query)

    def get_water_entries_for_date(self, query: GetWaterEntriesForDateQuery):
        return self._get_water_entries_for_date_handler.handle(query)

    def get_daily_progress(self, query: GetDailyProgressQuery):
        return self._get_daily_progress_handler.handle(query)
