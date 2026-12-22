
from datetime import datetime
from decimal import Decimal

from sqlalchemy.orm import Session

from app.models.transaction import Transaction
from app.models.order import Order
from app.data_access import transaction_repository


def get_transactions(db: Session):
    return transaction_repository.get_all_transactions(db)


def get_transaction(db: Session, transaction_id: int):
    transaction = transaction_repository.get_transaction_by_id(
        db, transaction_id
    )

    if not transaction:
        raise LookupError("Transaksi tidak ditemukan.")

    return transaction


def create_transaction(db: Session, order_id: int, payment_method: str):
    try:
        # Periksa apakah pesanan tersedia
        order = (
            db.query(Order)
            .filter(Order.id == order_id)
            .with_for_update()
            .first()
        )

        if not order:
            raise LookupError("Pesanan tidak ditemukan.")

        # Pesanan yang dibatalkan tidak dapat dibayar
        if order.order_status == "CANCELLED":
            raise ValueError("Pesanan yang dibatalkan tidak dapat dibayar.")

        # Cegah pembayaran ganda
        existing_transaction = (
            transaction_repository.get_transaction_by_order_id(
                db, order_id
            )
        )

        if existing_transaction:
            raise ValueError("Pesanan ini sudah memiliki transaksi pembayaran.")

        # Ambil nominal dari total pesanan
        amount = Decimal(str(order.total_amount))

        if amount <= 0:
            raise ValueError("Total pembayaran harus lebih dari nol.")

        # Buat transaksi pembayaran
        transaction = Transaction(
            order_id=order.id,
            amount=amount,
            payment_method=payment_method,
            payment_status="PAID",
            paid_at=datetime.now()
        )

        transaction_repository.create_transaction(db, transaction)

        db.commit()
        db.refresh(transaction)

        return transaction

    except Exception:
        db.rollback()
        raise
