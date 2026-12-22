
from sqlalchemy.orm import Session

from app.models.inventory_movement import InventoryMovement


def get_all_movements(db: Session):
    return (
        db.query(InventoryMovement)
        .order_by(InventoryMovement.id.desc())
        .all()
    )


def get_movement_by_id(db: Session, movement_id: int):
    return db.query(InventoryMovement).filter(
        InventoryMovement.id == movement_id
    ).first()


def create_movement(
    db: Session,
    ingredient_id: int,
    movement_type: str,
    quantity,
    notes: str = None
):
    movement = InventoryMovement(
        ingredient_id=ingredient_id,
        movement_type=movement_type,
        quantity=quantity,
        notes=notes
    )

    db.add(movement)
    db.flush()
    db.refresh(movement)

    return movement
