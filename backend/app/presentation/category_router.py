
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.database import get_db
from app.schemas.category_schema import (
    CategoryCreate,
    CategoryUpdate,
    CategoryResponse
)
from app.business_logic import category_service

router = APIRouter(
    prefix="/categories",
    tags=["Categories"]
)

@router.get("/", response_model=list[CategoryResponse])
def read_categories(db: Session = Depends(get_db)):
    return category_service.get_categories(db)

@router.get("/{category_id}", response_model=CategoryResponse)
def read_category(
    category_id: int,
    db: Session = Depends(get_db)
):
    try:
        return category_service.get_category(db, category_id)
    except LookupError as error:
        raise HTTPException(
            status_code=404,
            detail=str(error)
        )

@router.post(
    "/",
    response_model=CategoryResponse,
    status_code=status.HTTP_201_CREATED
)
def create_category(
    data: CategoryCreate,
    db: Session = Depends(get_db)
):
    try:
        return category_service.create_category(db, data)
    except ValueError as error:
        raise HTTPException(
            status_code=400,
            detail=str(error)
        )

@router.put("/{category_id}", response_model=CategoryResponse)
def update_category(
    category_id: int,
    data: CategoryUpdate,
    db: Session = Depends(get_db)
):
    try:
        return category_service.update_category(
            db, category_id, data
        )
    except LookupError as error:
        raise HTTPException(
            status_code=404,
            detail=str(error)
        )
    except ValueError as error:
        raise HTTPException(
            status_code=400,
            detail=str(error)
        )

@router.delete("/{category_id}")
def delete_category(
    category_id: int,
    db: Session = Depends(get_db)
):
    try:
        category_service.delete_category(db, category_id)
        return {"message": "Kategori berhasil dihapus."}
    except LookupError as error:
        raise HTTPException(
            status_code=404,
            detail=str(error)
        )
    except ValueError as error:
        raise HTTPException(
            status_code=400,
            detail=str(error)
        )