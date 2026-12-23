from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

from app.database import get_db
from app.schemas.ingredient_schema import (
    IngredientCreate,
    IngredientUpdate,
    IngredientResponse
)
from app.business_logic import ingredient_service


router = APIRouter(
    prefix="/ingredients",
    tags=["Ingredients"]
)


@router.get("/", response_model=list[IngredientResponse])
def read_ingredients(db: Session = Depends(get_db)):
    return ingredient_service.get_ingredients(db)


@router.get("/{ingredient_id}", response_model=IngredientResponse)
def read_ingredient(
    ingredient_id: int,
    db: Session = Depends(get_db)
):
    return ingredient_service.get_ingredient(
        db, ingredient_id
    )


@router.post(
    "/",
    response_model=IngredientResponse,
    status_code=status.HTTP_201_CREATED
)
def create_ingredient(
    data: IngredientCreate,
    db: Session = Depends(get_db)
):
    return ingredient_service.create_ingredient(
        db, data
    )


@router.put("/{ingredient_id}", response_model=IngredientResponse)
def update_ingredient(
    ingredient_id: int,
    data: IngredientUpdate,
    db: Session = Depends(get_db)
):
    return ingredient_service.update_ingredient(
        db, ingredient_id, data
    )


@router.delete("/{ingredient_id}")
def delete_ingredient(
    ingredient_id: int,
    db: Session = Depends(get_db)
):
    ingredient_service.delete_ingredient(
        db, ingredient_id
    )

    return {
        "message": "Bahan baku berhasil dihapus."
    }