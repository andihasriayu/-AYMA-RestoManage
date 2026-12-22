
from pydantic import BaseModel, Field, ConfigDict
from decimal import Decimal
from datetime import datetime


class OrderItemCreate(BaseModel):
    menu_id: int = Field(gt=0)
    quantity: int = Field(gt=0)


class OrderItemResponse(BaseModel):
    id: int
    order_id: int
    menu_id: int
    quantity: int
    unit_price: Decimal
    subtotal: Decimal
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)


class OrderItemUpdate(BaseModel):
    quantity: int = Field(gt=0)
