from decimal import Decimal

from pydantic import Field

from models.product import BaseProduct

__all__ = [
    "CartProduct"
]


class CartProduct(BaseProduct):
    quantity: int = Field(gt=0)

    @property
    def total_price(self) -> Decimal:
        return self.price * self.quantity
