from decimal import Decimal

from pydantic import BaseModel, ConfigDict

from src.models.cart_product import CartProduct

__all__ = [
    "OrderSummary", 
    "Order"
]


class OrderSummary(BaseModel):
    model_config = ConfigDict(frozen=True)

    subtotal: Decimal
    tax: Decimal
    total: Decimal


class Order(BaseModel):
    model_config = ConfigDict(frozen=True)

    products: tuple[CartProduct, ...]
    payment_information: str
    shipping_information: str
    summary: OrderSummary

    @property
    def calculated_subtotal(self) -> Decimal:
        return sum(
            (product.total_price for product in self.products),
            start=Decimal("0.00"),
        )

    @property
    def calculated_total(self) -> Decimal:
        return self.calculated_subtotal + self.summary.tax

    @property
    def total_quantity(self) -> int:
        return sum(
            product.quantity for product in self.products
        )
