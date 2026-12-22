
from decimal import Decimal

from sqlalchemy.orm import Session

from app.models.ingredient import Ingredient
from app.schemas.inventory_movement_schema import InventoryMovementCreate
from app.data_access import inventory_movement_repository


def get_movements(db: Session):
    return inventory_movement_repository.get_all_movements(db)


def get_movement(db: Session, movement_id: int):
    movement = inventory_movement_repository.get_movement_by_id(
        db, movement_id
    )

    if not movement:
        raise LookupError("Riwayat persediaan tidak ditemukan.")

    return movement


def create_movement(
    db: Session,
    data: InventoryMovementCreate
):
    try:
        ingredient = (
            db.query(Ingredient)
            .filter(Ingredient.id == data.ingredient_id)
            .with_for_update()
            .first()
        )

        if not ingredient:
            raise LookupError("Bahan baku tidak ditemukan.")

        quantity = Decimal(str(data.quantity))
        current_stock = Decimal(str(ingredient.stock_quantity))

        if quantity <= 0:
            raise ValueError("Jumlah bahan harus lebih dari nol.")

        if data.movement_type == "IN":
            ingredient.stock_quantity = current_stock + quantity

        elif data.movement_type == "OUT":
            if current_stock < quantity:
                raise ValueError(
                    "Stok tidak mencukupi untuk pengeluaran bahan."
                )

            ingredient.stock_quantity = current_stock - quantity

        else:
            raise ValueError("Jenis pergerakan stok tidak valid.")

        movement = inventory_movement_repository.create_movement(
            db=db,
            ingredient_id=data.ingredient_id,
            movement_type=data.movement_type,
            quantity=quantity,
            notes=data.notes
        )

        db.commit()
        db.refresh(movement)

        return movement

    except Exception:
        db.rollback()
        raise
