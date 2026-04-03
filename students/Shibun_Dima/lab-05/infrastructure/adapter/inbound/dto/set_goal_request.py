from pydantic import BaseModel # type: ignore

class SetGoalRequest(BaseModel):
    goal_ml: int
