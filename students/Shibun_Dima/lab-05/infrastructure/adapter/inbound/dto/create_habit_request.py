from pydantic import BaseModel # type: ignore

class CreateHabitRequest(BaseModel):
    name: str
