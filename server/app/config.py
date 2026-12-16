from datetime import time
from functools import lru_cache
from typing import Self

from pydantic import Field, SecretStr, model_validator
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_prefix="SKYTRACKER_",
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )

    # Observer position on the area
    home_latitude: float = Field(ge=-90, le=90)
    home_longitude: float = Field(ge=-180, le=180)
    radius_km: float = Field(default=50, gt=0, le=200)

    # OpenSky Network API
    opensky_client_id: str = ""
    opensky_client_secret: SecretStr = SecretStr("")

    # Polling schedule
    poll_interval_s: int = Field(default=15, ge=5)
    active_from: time = time(9, 0)
    active_until: time = time(0, 0)

    # Mock mode
    mock_mode: bool = True

    @model_validator(mode="after")
    def _require_credentials_outside_mock_mode(self) -> Self:
        if not self.mock_mode and not (
            self.opensky_client_id and self.opensky_client_secret.get_secret_value()
        ):
            raise ValueError("OpenSky credentials are required when mock_mode is false")
        return self


@lru_cache
def get_settings() -> Settings:
    return Settings()
