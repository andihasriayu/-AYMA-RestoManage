
from pydantic import BaseModel, Field, ConfigDict
from typing import Optional


class IngredientCreate(BaseModel):
    name: str = Field(min_length=3, max_length=150)
    unit: str = Field(min_length=1, max_length=30)
    stock_quantity: float = Field(default=0, ge=0)
    minimum_stock: float = Field(default=0, ge=0)


class IngredientUpdate(BaseModel):
    name: Optional[str] = Field(default=None, min_length=3, max_length=150)
    unit: Optional[str] = Field(default=None, min_length=1, max_length=30)
    stock_quantity: Optional[float] = Field(default=None, ge=0)
    minimum_stock: Optional[float] = Field(default=None, ge=0)


class IngredientResponse(BaseModel):
    id: int
    name: str
    unit: str
    stock_quantity: float
    minimum_stock: float

    model_config = ConfigDict(from_attributes=True)
