from enum import Enum
from typing import Optional
from pydantic import BaseModel, field_validator, model_validator

class OrderSide(str, Enum):
    BUY = "BUY"
    SELL = "SELL"

class OrderType(str, Enum):
    MARKET = "MARKET"
    LIMIT = "LIMIT"

class OrderRequest(BaseModel):
    symbol: str
    side: OrderSide
    order_type: OrderType
    quantity: float
    price: Optional[float] = None

    @field_validator("symbol")
    @classmethod
    def validate_symbol(cls, value):
        if not value.strip():
            raise ValueError("Symbol cannot be empty")
        return value.upper()

    @field_validator("quantity")
    @classmethod
    def validate_quantity(cls, value):
        if value <= 0:
            raise ValueError("Quantity must be greater than 0")
        return value

    @model_validator(mode="after")
    def validate_limit_price(self):
        if self.order_type == OrderType.LIMIT:
            if self.price is None:
                raise ValueError("Price is required for LIMIT orders")
            if self.price <= 0:
                raise ValueError("Price must be greater than 0")
        return self
