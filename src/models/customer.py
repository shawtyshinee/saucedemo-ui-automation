from pydantic import BaseModel, ConfigDict

__all__ = [
    "Customer"
]


class Customer(BaseModel):
    model_config = ConfigDict(frozen=True)

    first_name: str
    last_name: str
    postal_code: str
