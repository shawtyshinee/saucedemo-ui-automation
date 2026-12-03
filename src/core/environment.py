from functools import lru_cache
from pathlib import Path

from pydantic import Field, HttpUrl, SecretStr
from pydantic_settings import BaseSettings, SettingsConfigDict

__all__ = [
    "EnvironmentConfig", 
    "get_environment"
]


_ENV_FILE = Path(__file__).resolve().parents[1] / ".env"


class EnvironmentConfig(BaseSettings):

    model_config = SettingsConfigDict(
        env_file=_ENV_FILE,
        env_file_encoding="utf-8",
        env_prefix="SAUCE_",
        case_sensitive=False,
        extra="ignore",
        frozen=True,
        hide_input_in_errors=True,
    )

    base_url: HttpUrl

    standard_username: str = Field(min_length=1)
    locked_out_username: str = Field(min_length=1)
    problem_username: str = Field(min_length=1)
    performance_glitch_username: str = Field(min_length=1)
    error_username: str = Field(min_length=1)
    visual_username: str = Field(min_length=1)

    password: SecretStr = Field(min_length=1)


@lru_cache(maxsize=1)
def get_environment() -> EnvironmentConfig:
    return EnvironmentConfig()
