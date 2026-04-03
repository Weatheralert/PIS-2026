from fastapi import FastAPI # type: ignore

app = FastAPI(title="Notification Service")


@app.get("/health")
def health():
    return {"status": "ok"}
