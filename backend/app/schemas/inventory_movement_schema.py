
from pydantic import BaseModel, Field, ConfigDict
from typing import Optional, Literal
from datetime import datetime


class InventoryMovementCreate(BaseModel):
    ingredient_id: int
    movement_type: Literal["IN", "OUT"]
    quantity: float = Field(gt=0)
    notes: Optional[str] = None


class InventoryMovementResponse(BaseModel):
    id: int
    ingredient_id: int
    movement_type: str
    quantity: float
    notes: Optional[str] = None
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)
