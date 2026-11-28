from typing import Annotated
from urllib.parse import urlsplit

from pydantic import Field, field_validator
from pydantic_settings import BaseSettings, NoDecode, SettingsConfigDict

class Settings(BaseSettings):
    PROJECT_NAME: str = "LeadSense"
    Database_URL: str = "sqlite+aiosqlite:///./leadsense.db"
    # Echo prints every SQL statement with its values; keep it off outside debugging.
    DB_ECHO: bool = False
    SCHEDULER_ENABLED: bool = True
    # The floor protects the GitHub search quota from a mistyped value.
    SYNC_INTERVAL_MINUTES: int = Field(default=60, ge=5)
    # Largest request body the API accepts, in bytes. The floor keeps every valid lead accepted
    # when the value is mistyped: the fullest one is about 22 KB in its longest JSON spelling.
    MAX_BODY_BYTES: int = Field(default=65_536, ge=32_768)
    # Seconds a request body may take to arrive in full, counted from the first read; a slower one gets 408.
    # Thirty lets the largest body through at 17 kbit/s, a poor mobile line, and a lead of a few kilobytes
    # needs a fraction of that. The floor leaves time for lost packets to be sent again.
    BODY_TIMEOUT_SECONDS: int = Field(default=30, ge=5)
    # Browser origins that may call the API; comma-separated in the environment.
    # Port 5500 is where the dashboard is served, port 8000 is the API itself.
    CORS_ORIGINS: Annotated[list[str], NoDecode] = [
        "http://127.0.0.1:5500",
        "http://localhost:5500",
        "http://127.0.0.1:8000",
        "http://localhost:8000",
    ]

    model_config = SettingsConfigDict(env_file=".env", case_sensitive=True)

    @field_validator("CORS_ORIGINS", mode="before")
    @classmethod
    def parse_origins(cls, value):
        items = value.split(",") if isinstance(value, str) else list(value)
        origins = [str(item).strip().rstrip("/").lower() for item in items if str(item).strip()]
        for origin in origins:
            parts = urlsplit(origin)
            exact = parts.scheme in ("http", "https") and parts.hostname and not (parts.path or parts.query or parts.fragment)
            if not exact or "*" in origin or "@" in origin:
                raise ValueError(f"CORS_ORIGINS needs exact origins like http://127.0.0.1:5500, got {origin!r}")
        return origins

settings = Settings()
