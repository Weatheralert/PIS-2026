from fastapi import FastAPI # type: ignore
from .api.routes import router

app = FastAPI(title="Habit Service")

app.include_router(router)
