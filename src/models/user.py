from pydantic import BaseModel, ConfigDict, SecretStr

__all__ = [
    "User"
]


class User(BaseModel):
    model_config = ConfigDict(frozen=True)

    username: str
    password: SecretStr
