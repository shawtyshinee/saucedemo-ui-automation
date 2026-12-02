from decimal import Decimal
from pydantic import BaseModel, ConfigDict, Field

__all__ = [
    "Product"
]


class Product(BaseModel):
    model_config = ConfigDict(frozen=True)

    name: str
    description: str
    price: Decimal = Field(ge=0)
    image_src: str
 