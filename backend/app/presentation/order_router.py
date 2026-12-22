
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.database import get_db

from app.schemas.order_schema import (
    OrderCreate,
    OrderResponse,
    OrderStatusUpdate
)

from app.schemas.order_item_schema import (
    OrderItemCreate,
    OrderItemResponse
)

from app.business_logic import order_service
from app.data_access import order_item_repository


router = APIRouter(
    prefix="/orders",
    tags=["Orders"]
)


@router.get("/", response_model=list[OrderResponse])
def read_orders(db: Session = Depends(get_db)):
    return order_service.get_orders(db)


@router.get("/{order_id}", response_model=OrderResponse)
def read_order(
    order_id: int,
    db: Session = Depends(get_db)
):
    try:
        return order_service.get_order(db, order_id)
    except LookupError as error:
        raise HTTPException(status_code=404, detail=str(error))


@router.post(
    "/",
    response_model=OrderResponse,
    status_code=status.HTTP_201_CREATED
)
def create_order(
    order_data: OrderCreate,
    items_data: list[OrderItemCreate],
    db: Session = Depends(get_db)
):
    try:
        return order_service.create_order(
            db,
            order_data,
            items_data
        )

    except LookupError as error:
        raise HTTPException(status_code=404, detail=str(error))

    except ValueError as error:
        raise HTTPException(status_code=400, detail=str(error))


@router.get(
    "/{order_id}/items",
    response_model=list[OrderItemResponse]
)
def read_order_items(
    order_id: int,
    db: Session = Depends(get_db)
):
    try:
        order_service.get_order(db, order_id)

        return order_item_repository.get_items_by_order(
            db, order_id
        )

    except LookupError as error:
        raise HTTPException(status_code=404, detail=str(error))


@router.patch(
    "/{order_id}/status",
    response_model=OrderResponse
)
def update_order_status(
    order_id: int,
    data: OrderStatusUpdate,
    db: Session = Depends(get_db)
):
    try:
        return order_service.update_order_status(
            db,
            order_id,
            data.order_status
        )

    except LookupError as error:
        raise HTTPException(status_code=404, detail=str(error))
