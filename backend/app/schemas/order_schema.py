
from pydantic import BaseModel, Field, ConfigDict
from typing import Optional, Literal
from datetime import datetime
from decimal import Decimal


class OrderCreate(BaseModel):
    customer_name: Optional[str] = None
    order_type: Literal["DINE_IN", "TAKEAWAY"]
    table_number: Optional[int] = Field(default=None, gt=0)
    notes: Optional[str] = None


class OrderResponse(BaseModel):
    id: int
    customer_name: Optional[str]
    order_type: str
    table_number: Optional[int]
    order_status: str
    total_amount: Decimal
    notes: Optional[str]
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)


class OrderStatusUpdate(BaseModel):
    order_status: Literal[
        "PENDING",
        "PROCESSING",
        "COMPLETED",
        "CANCELLED"
    ]
