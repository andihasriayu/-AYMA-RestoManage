
from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

from app.database import get_db
from app.schemas.transaction_schema import (
    TransactionCreate,
    TransactionResponse
)
from app.business_logic import transaction_service


router = APIRouter(
    prefix="/transactions",
    tags=["Transactions"]
)


@router.get(
    "/",
    response_model=list[TransactionResponse]
)
def read_transactions(db: Session = Depends(get_db)):
    return transaction_service.get_transactions(db)


@router.get(
    "/{transaction_id}",
    response_model=TransactionResponse
)
def read_transaction(
    transaction_id: int,
    db: Session = Depends(get_db)
):
    return transaction_service.get_transaction(
        db,
        transaction_id
    )


@router.post(
    "/",
    response_model=TransactionResponse,
    status_code=status.HTTP_201_CREATED
)
def create_transaction(
    data: TransactionCreate,
    db: Session = Depends(get_db)
):
    return transaction_service.create_transaction(
        db=db,
        order_id=data.order_id,
        payment_method=data.payment_method
    )
