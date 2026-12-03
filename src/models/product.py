from decimal import Decimal

from pydantic import BaseModel, ConfigDict, Field

__all__ = [
    "BaseProduct", 
    "Product"
]


class BaseProduct(BaseModel):
    model_config = ConfigDict(frozen=True)

    name: str
    description: str
    price: Decimal = Field(ge=0)


class Product(BaseProduct):
    image_src: str
