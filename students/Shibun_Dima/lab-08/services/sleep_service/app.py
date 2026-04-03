from fastapi import FastAPI  # type: ignore
from .api.routes import router

app = FastAPI(title="Sleep Service")

app.include_router(router)
