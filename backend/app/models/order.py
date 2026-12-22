
from sqlalchemy import (
    Column, Integer, String, Numeric, DateTime,
    Text, CheckConstraint
)
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from app.database import Base


class Order(Base):
    __tablename__ = "orders"

    __table_args__ = (
        CheckConstraint(
            "order_type IN ('DINE_IN', 'TAKEAWAY')",
            name="check_order_type"
        ),
        CheckConstraint(
            "(order_type = 'DINE_IN' AND table_number IS NOT NULL) OR "
            "(order_type = 'TAKEAWAY' AND table_number IS NULL)",
            name="check_order_table_number"
        ),
    )

    id = Column(Integer, primary_key=True, index=True)
    customer_name = Column(String(150), nullable=True)
    order_type = Column(String(20), nullable=False)
    table_number = Column(Integer, nullable=True)
    order_status = Column(String(30), default="PENDING", nullable=False)
    total_amount = Column(Numeric(12, 2), default=0, nullable=False)
    notes = Column(Text, nullable=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())

    items = relationship(
        "OrderItem",
        back_populates="order",
        cascade="all, delete-orphan"
    )

    transaction = relationship(
        "Transaction",
        back_populates="order",
        uselist=False,
        cascade="all, delete-orphan"
    )
