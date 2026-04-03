from pydantic import BaseModel # type: ignore

class LogWaterRequest(BaseModel):
    volume_ml: int
