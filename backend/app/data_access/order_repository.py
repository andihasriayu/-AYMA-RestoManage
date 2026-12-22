
from sqlalchemy.orm import Session

from app.models.order import Order
from app.models.order_item import OrderItem


def get_all_orders(db: Session):
    return (
        db.query(Order)
        .order_by(Order.id.desc())
        .all()
    )


def get_order_by_id(db: Session, order_id: int):
    return db.query(Order).filter(
        Order.id == order_id
    ).first()


def create_order(db: Session, order: Order):
    db.add(order)
    db.flush()
    db.refresh(order)

    return order


def get_order_items(db: Session, order_id: int):
    return db.query(OrderItem).filter(
        OrderItem.order_id == order_id
    ).all()
