"""Runtime settings, read from environment variables (prefix HCM_)."""

from functools import lru_cache
from urllib.parse import quote

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_prefix="HCM_", env_file=".env", extra="ignore")

    environment: str = "local"
    log_level: str = "INFO"
    database_url: str | None = None
    # On AWS the ECS task receives the parts separately; the password comes from Secrets Manager.
    db_host: str | None = None
    db_port: int = 5432
    db_name: str = "hcm"
    db_user: str | None = None
    db_password: str | None = None
    version: str = "0.1.0"
    git_sha: str = "unknown"

    @property
    def effective_database_url(self) -> str | None:
        if self.database_url:
            return self.database_url
        if self.db_host and self.db_user and self.db_password:
            user, pwd = quote(self.db_user, safe=""), quote(self.db_password, safe="")
            return (
                f"postgresql+psycopg://{user}:{pwd}@{self.db_host}:{self.db_port}/{self.db_name}"
                "?sslmode=require"
            )
        return None


@lru_cache
def get_settings() -> Settings:
    return Settings()
