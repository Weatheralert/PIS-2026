from lab_07.application.commands import CreateHabitCommand, AssignGoalCommand, AddWaterCommand # type: ignore
from lab_07.domain.entities import Habit # type: ignore
from lab_07.infrastructure.write_repository import HabitRepository # type: ignore
from lab_07.infrastructure.projections import HabitProjections # type: ignore
 

class HabitCommandHandler:
    def __init__(self, repo: HabitRepository, projections: HabitProjections) -> None:
        self.repo = repo
        self.projections = projections

    def handle_create(self, cmd: CreateHabitCommand) -> None:
        habit = Habit.create(id=cmd.id, name=cmd.name)
        self.repo.save(habit)
        for e in habit.events:
            self.projections.project(e)
        habit.events.clear()

    def handle_assign_goal(self, cmd: AssignGoalCommand) -> None:
        habit = self.repo.get(cmd.id)
        if habit is None:
            raise ValueError("Habit not found")
        habit.assign_goal(cmd.amount)
        self.repo.save(habit)
        for e in habit.events:
            self.projections.project(e)
        habit.events.clear()

    def handle_add_water(self, cmd: AddWaterCommand) -> None:
        habit = self.repo.get(cmd.id)
        if habit is None:
            raise ValueError("Habit not found")
        habit.add_water(cmd.amount)
        self.repo.save(habit)
        for e in habit.events:
            self.projections.project(e)
        habit.events.clear()
