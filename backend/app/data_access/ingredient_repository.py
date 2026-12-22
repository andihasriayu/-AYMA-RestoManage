
from sqlalchemy.orm import Session

from app.models.ingredient import Ingredient
from app.schemas.ingredient_schema import (
    IngredientCreate,
    IngredientUpdate
)


def get_all_ingredients(db: Session):
    return db.query(Ingredient).order_by(Ingredient.id.asc()).all()


def get_ingredient_by_id(db: Session, ingredient_id: int):
    return db.query(Ingredient).filter(
        Ingredient.id == ingredient_id
    ).first()


def create_ingredient(db: Session, ingredient: IngredientCreate):
    db_ingredient = Ingredient(
        name=ingredient.name,
        unit=ingredient.unit,
        stock_quantity=ingredient.stock_quantity,
        minimum_stock=ingredient.minimum_stock
    )

    db.add(db_ingredient)
    db.commit()
    db.refresh(db_ingredient)

    return db_ingredient


def update_ingredient(
    db: Session,
    ingredient_id: int,
    ingredient_data: IngredientUpdate
):
    db_ingredient = get_ingredient_by_id(db, ingredient_id)

    if not db_ingredient:
        return None

    update_data = ingredient_data.model_dump(exclude_unset=True)

    for key, value in update_data.items():
        setattr(db_ingredient, key, value)

    db.commit()
    db.refresh(db_ingredient)

    return db_ingredient


def delete_ingredient(db: Session, ingredient_id: int):
    db_ingredient = get_ingredient_by_id(db, ingredient_id)

    if not db_ingredient:
        return None

    db.delete(db_ingredient)
    db.commit()

    return db_ingredient
