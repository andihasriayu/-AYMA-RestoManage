
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.database import get_db
from app.schemas.inventory_movement_schema import (
    InventoryMovementCreate,
    InventoryMovementResponse
)
from app.business_logic import inventory_movement_service


router = APIRouter(
    prefix="/inventory-movements",
    tags=["Inventory Movements"]
)


@router.get("/", response_model=list[InventoryMovementResponse])
def read_movements(db: Session = Depends(get_db)):
    return inventory_movement_service.get_movements(db)


@router.get("/{movement_id}", response_model=InventoryMovementResponse)
def read_movement(
    movement_id: int,
    db: Session = Depends(get_db)
):
    try:
        return inventory_movement_service.get_movement(
            db, movement_id
        )
    except LookupError as error:
        raise HTTPException(status_code=404, detail=str(error))


@router.post(
    "/",
    response_model=InventoryMovementResponse,
    status_code=status.HTTP_201_CREATED
)
def create_movement(
    data: InventoryMovementCreate,
    db: Session = Depends(get_db)
):
    try:
        return inventory_movement_service.create_movement(db, data)
    except LookupError as error:
        raise HTTPException(status_code=404, detail=str(error))
    except ValueError as error:
        raise HTTPException(status_code=400, detail=str(error))
