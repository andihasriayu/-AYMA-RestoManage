from sqlalchemy.orm import Session

from app.models.ingredient import Ingredient
from app.schemas.ingredient_schema import (
    IngredientCreate,
    IngredientUpdate
)
from app.data_access import ingredient_repository
from app.exceptions.business_exceptions import (
    ResourceNotFoundError,
    InvalidIngredientError
)


def get_ingredients(db: Session):
    return ingredient_repository.get_all_ingredients(db)


def get_ingredient(db: Session, ingredient_id: int):
    ingredient = ingredient_repository.get_ingredient_by_id(
        db, ingredient_id
    )

    if not ingredient:
        raise ResourceNotFoundError("Bahan baku tidak ditemukan.")

    return ingredient


def create_ingredient(db: Session, data: IngredientCreate):
    name = data.name.strip()
    unit = data.unit.strip()

    if len(name) < 3:
        raise InvalidIngredientError(
            "Nama bahan minimal 3 karakter."
        )

    if not unit:
        raise InvalidIngredientError(
            "Satuan bahan harus diisi."
        )

    existing = db.query(Ingredient).filter(
        Ingredient.name.ilike(name)
    ).first()

    if existing:
        raise InvalidIngredientError(
            "Nama bahan baku sudah digunakan."
        )

    clean_data = IngredientCreate(
        name=name,
        unit=unit,
        stock_quantity=data.stock_quantity,
        minimum_stock=data.minimum_stock
    )

    return ingredient_repository.create_ingredient(
        db, clean_data
    )


def update_ingredient(
    db: Session,
    ingredient_id: int,
    data: IngredientUpdate
):
    get_ingredient(db, ingredient_id)

    update_data = data.model_dump(exclude_unset=True)

    if "name" in update_data and update_data["name"] is not None:
        name = update_data["name"].strip()

        if len(name) < 3:
            raise InvalidIngredientError(
                "Nama bahan minimal 3 karakter."
            )

        existing = db.query(Ingredient).filter(
            Ingredient.name.ilike(name),
            Ingredient.id != ingredient_id
        ).first()

        if existing:
            raise InvalidIngredientError(
                "Nama bahan baku sudah digunakan."
            )

        update_data["name"] = name

    if "unit" in update_data and update_data["unit"] is not None:
        unit = update_data["unit"].strip()

        if not unit:
            raise InvalidIngredientError(
                "Satuan bahan harus diisi."
            )

        update_data["unit"] = unit

    if update_data.get("stock_quantity") is not None:
        if update_data["stock_quantity"] < 0:
            raise InvalidIngredientError(
                "Stok tidak boleh negatif."
            )

    if update_data.get("minimum_stock") is not None:
        if update_data["minimum_stock"] < 0:
            raise InvalidIngredientError(
                "Stok minimum tidak boleh negatif."
            )

    return ingredient_repository.update_ingredient(
        db,
        ingredient_id,
        IngredientUpdate(**update_data)
    )


def delete_ingredient(db: Session, ingredient_id: int):
    ingredient = get_ingredient(db, ingredient_id)

    if ingredient.inventory_movements:
        raise InvalidIngredientError(
            "Bahan baku memiliki riwayat persediaan "
            "dan tidak dapat dihapus."
        )

    return ingredient_repository.delete_ingredient(
        db, ingredient_id
    )