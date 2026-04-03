from lab_07.infrastructure.write_repository import HabitRepository # type: ignore 
from lab_07.infrastructure.read_repository import HabitViewRepository # type: ignore 
from lab_07.infrastructure.projections import HabitProjections # type: ignore 
from lab_07.application.handlers import HabitCommandHandler # type: ignore 
from lab_07.application.query_handlers import HabitQueryHandler # type: ignore 
from lab_07.application.commands import CreateHabitCommand, AssignGoalCommand, AddWaterCommand # type: ignore 
from lab_07.application.queries import GetHabitViewQuery # type: ignore 


def test_cqrs_flow():
    write_repo = HabitRepository()
    read_repo = HabitViewRepository()
    projections = HabitProjections(read_repo)
    cmd_handler = HabitCommandHandler(write_repo, projections)
    query_handler = HabitQueryHandler(read_repo)

    cmd_handler.handle_create(CreateHabitCommand(id=1, name="Пить воду"))
    cmd_handler.handle_assign_goal(AssignGoalCommand(id=1, amount=2000))
    cmd_handler.handle_add_water(AddWaterCommand(id=1, amount=500))
    cmd_handler.handle_add_water(AddWaterCommand(id=1, amount=1500))

    view = query_handler.handle_get(GetHabitViewQuery(id=1))

    assert view is not None
    assert view.name == "Пить воду"
    assert view.daily_goal == 2000
    assert view.progress == 2000
    assert view.goal_completed is True
