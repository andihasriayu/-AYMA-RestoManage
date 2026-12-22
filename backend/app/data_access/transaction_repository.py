
from sqlalchemy.orm import Session
from app.models.transaction import Transaction


def get_all_transactions(db: Session):
    return (
        db.query(Transaction)
        .order_by(Transaction.id.desc())
        .all()
    )


def get_transaction_by_id(db: Session, transaction_id: int):
    return (
        db.query(Transaction)
        .filter(Transaction.id == transaction_id)
        .first()
    )


def get_transaction_by_order_id(db: Session, order_id: int):
    return (
        db.query(Transaction)
        .filter(Transaction.order_id == order_id)
        .first()
    )


def create_transaction(db: Session, transaction: Transaction):
    db.add(transaction)
    db.flush()
    db.refresh(transaction)
    return transaction
