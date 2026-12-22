
from pydantic import BaseModel, Field, ConfigDict
from decimal import Decimal
from datetime import datetime
from typing import Literal, Optional


class TransactionCreate(BaseModel):
    order_id: int = Field(gt=0)
    payment_method: Literal["CASH", "TRANSFER", "QRIS"]


class TransactionResponse(BaseModel):
    id: int
    order_id: int
    amount: Decimal
    payment_method: str
    payment_status: str
    paid_at: Optional[datetime] = None
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)
