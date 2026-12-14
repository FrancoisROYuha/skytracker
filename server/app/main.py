from fastapi import FastAPI

app = FastAPI(title="SkyTracker")


@app.get("/api/health")
async def health() -> dict[str, str]:
    """Liveness check used by the frontend and the deployment scripts."""
    return {"status": "ok"}