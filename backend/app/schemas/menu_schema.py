
from pydantic import BaseModel, Field, ConfigDict
from typing import Optional


class MenuCreate(BaseModel):
    category_id: int
    name: str = Field(min_length=3, max_length=150)
    description: Optional[str] = None
    price: float = Field(gt=0)


class MenuUpdate(BaseModel):
    category_id: Optional[int] = None
    name: Optional[str] = Field(default=None, min_length=3, max_length=150)
    description: Optional[str] = None
    price: Optional[float] = Field(default=None, gt=0)
    is_available: Optional[bool] = None


class MenuResponse(BaseModel):
    id: int
    category_id: int
    name: str
    description: Optional[str] = None
    price: float
    is_available: bool

    model_config = ConfigDict(from_attributes=True)
