from collections.abc import AsyncGenerator
from contextlib import asynccontextmanager
from typing import Annotated

from fastapi import Depends, FastAPI

from app.config import Settings, get_settings


@asynccontextmanager
async def lifespan(_app: FastAPI) -> AsyncGenerator[None, None]:
    get_settings()  # Fail fast: validate the configuration at the startup
    yield


app = FastAPI(title="SkyTracker", lifespan=lifespan)

SettingsDep = Annotated[Settings, Depends(get_settings)]


@app.get("/api/health")
async def health() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/api/config")
async def public_config(settings: SettingsDep) -> dict[str, float]:
    return {
        "latitude": settings.home_latitude,
        "longitude": settings.home_longitude,
        "radius_km": settings.radius_km,
    }
