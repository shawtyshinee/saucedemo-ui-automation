from pydantic import BaseModel, Field, HttpUrl, ConfigDict
from typing import Literal

__all__ = [
    "TestConfig"
]


class TestConfig(BaseModel):
    model_config = ConfigDict(frozen=True)
    
    base_url: HttpUrl
    browser: Literal["chrome", "firefox"]
    headless: bool = False
    timeout: float = Field(default=10.0, gt=0)
    window_width: int = Field(default=1920, gt=0)
    window_height: int = Field(default=1080, gt=0)
