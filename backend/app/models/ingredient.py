from sqlalchemy import Column, Integer, String, Numeric, DateTime
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func

from app.database import Base


class Ingredient(Base):
    __tablename__ = "ingredients"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(150), unique=True, nullable=False)
    unit = Column(String(30), nullable=False)
    stock_quantity = Column(Numeric(12, 2), default=0, nullable=False)
    minimum_stock = Column(Numeric(12, 2), default=0, nullable=False)

    created_at = Column(
        DateTime(timezone=True),
        server_default=func.now()
    )

    inventory_movements = relationship(
        "InventoryMovement",
        back_populates="ingredient"
    )