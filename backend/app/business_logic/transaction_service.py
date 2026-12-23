
from decimal import Decimal

from sqlalchemy.orm import Session

from app.models.transaction import Transaction
from app.models.order import Order
from app.data_access import transaction_repository

from app.business_logic.payment_strategy import (
    CashPayment,
    TransferPayment,
    QRISPayment
)

from app.business_logic.payment_service import PaymentService

from app.exceptions.business_exceptions import (
    ResourceNotFoundError,
    InvalidTransactionError
)


# Daftar implementasi metode pembayaran
PAYMENT_PROCESSORS = {
    "CASH": CashPayment,
    "TRANSFER": TransferPayment,
    "QRIS": QRISPayment
}


def get_transactions(db: Session):
    return transaction_repository.get_all_transactions(db)


def get_transaction(db: Session, transaction_id: int):
    transaction = transaction_repository.get_transaction_by_id(
        db, transaction_id
    )

    if not transaction:
        raise ResourceNotFoundError(
            "Transaksi tidak ditemukan."
        )

    return transaction


def create_transaction(db: Session, order_id: int, payment_method: str):
    try:
        # Periksa apakah metode pembayaran tersedia
        processor_class = PAYMENT_PROCESSORS.get(payment_method)

        if processor_class is None:
            raise InvalidTransactionError(
                "Metode pembayaran tidak didukung."
            )

        # Periksa apakah pesanan tersedia
        order = (
            db.query(Order)
            .filter(Order.id == order_id)
            .with_for_update()
            .first()
        )

        if not order:
            raise ResourceNotFoundError(
                "Pesanan tidak ditemukan."
            )

        # Pesanan yang dibatalkan tidak dapat dibayar
        if order.order_status == "CANCELLED":
            raise InvalidTransactionError(
                "Pesanan yang dibatalkan tidak dapat dibayar."
            )

        # Cegah pembayaran ganda
        existing_transaction = (
            transaction_repository.get_transaction_by_order_id(
                db, order_id
            )
        )

        if existing_transaction:
            raise InvalidTransactionError(
                "Pesanan ini sudah memiliki transaksi pembayaran."
            )

        # Ambil nominal dari total pesanan
        amount = Decimal(str(order.total_amount))

        if amount <= 0:
            raise InvalidTransactionError(
                "Total pembayaran harus lebih dari nol."
            )

        # Inisialisasi metode pembayaran menggunakan Dependency Injection
        payment_processor = processor_class()
        payment_service = PaymentService(payment_processor)

        # Proses pembayaran
        payment_result = payment_service.pay(amount)

        # Simpan transaksi ke database
        transaction = Transaction(
            order_id=order.id,
            amount=amount,
            payment_method=payment_result["payment_method"],
            payment_status=payment_result["payment_status"],
            paid_at=payment_result["paid_at"]
        )

        transaction_repository.create_transaction(
            db, transaction
        )

        db.commit()
        db.refresh(transaction)

        return transaction

    except Exception:
        db.rollback()
        raise
