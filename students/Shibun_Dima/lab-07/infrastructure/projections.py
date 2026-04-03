from lab_07.infrastructure.read_repository import HabitViewRepository, HabitView # type: ignore 
from lab_07.domain.events import HabitCreated, GoalAssigned, WaterAdded, GoalCompleted # type: ignore 


class HabitProjections:
    def __init__(self, repo: HabitViewRepository) -> None:
        self.repo = repo

    def project(self, event: object) -> None:
        if isinstance(event, HabitCreated):
            view = HabitView(
                id=event.habit_id, # type: ignore 
                name=event.name, # type: ignore 
                daily_goal=None,
                progress=0,
                goal_completed=False,
            )
            self.repo.upsert(view)

        elif isinstance(event, GoalAssigned):
            view = self.repo.get(event.habit_id) # type: ignore 
            if view:
                view.daily_goal = event.amount # type: ignore 
                self.repo.upsert(view)

        elif isinstance(event, WaterAdded):
            view = self.repo.get(event.habit_id) # type: ignore 
            if view:
                view.progress += event.amount # type: ignore 
                self.repo.upsert(view)

        elif isinstance(event, GoalCompleted):
            view = self.repo.get(event.habit_id) # type: ignore 
            if view:
                view.goal_completed = True
                self.repo.upsert(view)
