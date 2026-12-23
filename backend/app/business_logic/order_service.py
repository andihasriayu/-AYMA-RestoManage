
from decimal import Decimal

from sqlalchemy.orm import Session

from app.models.order import Order
from app.models.order_item import OrderItem
from app.models.menu import Menu

from app.schemas.order_schema import OrderCreate
from app.schemas.order_item_schema import OrderItemCreate

from app.data_access import order_repository

from app.exceptions.business_exceptions import (
    ResourceNotFoundError,
    InvalidOrderError
)


def get_orders(db: Session):
    return order_repository.get_all_orders(db)


def get_order(db: Session, order_id: int):
    order = order_repository.get_order_by_id(db, order_id)

    if not order:
        raise ResourceNotFoundError("Pesanan tidak ditemukan.")

    return order


def create_order(
    db: Session,
    order_data: OrderCreate,
    items_data: list[OrderItemCreate]
):
    if not items_data:
        raise InvalidOrderError(
            "Pesanan harus memiliki minimal satu menu."
        )

    if order_data.order_type == "DINE_IN":
        if order_data.table_number is None:
            raise InvalidOrderError(
                "Pesanan dine-in wajib memiliki nomor meja."
            )

    elif order_data.order_type == "TAKEAWAY":
        if order_data.table_number is not None:
            raise InvalidOrderError(
                "Pesanan takeaway tidak memerlukan nomor meja."
            )

    try:
        order = Order(
            customer_name=order_data.customer_name,
            order_type=order_data.order_type,
            table_number=order_data.table_number,
            order_status="PENDING",
            total_amount=Decimal("0"),
            notes=order_data.notes
        )

        db.add(order)
        db.flush()

        total_amount = Decimal("0")

        for item_data in items_data:
            menu = db.query(Menu).filter(
                Menu.id == item_data.menu_id
            ).with_for_update().first()

            if not menu:
                raise ResourceNotFoundError(
                    f"Menu dengan ID {item_data.menu_id} tidak ditemukan."
                )

            if not menu.is_available:
                raise InvalidOrderError(
                    f"Menu {menu.name} sedang tidak tersedia."
                )

            unit_price = Decimal(str(menu.price))
            subtotal = unit_price * item_data.quantity

            order_item = OrderItem(
                order_id=order.id,
                menu_id=menu.id,
                quantity=item_data.quantity,
                unit_price=unit_price,
                subtotal=subtotal
            )

            db.add(order_item)
            total_amount += subtotal

        order.total_amount = total_amount

        db.commit()
        db.refresh(order)

        return order

    except Exception:
        db.rollback()
        raise


def update_order_status(
    db: Session,
    order_id: int,
    new_status: str
):
    order = get_order(db, order_id)

    order.order_status = new_status

    db.commit()
    db.refresh(order)

    return order
