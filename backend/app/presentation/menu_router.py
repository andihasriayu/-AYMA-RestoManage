
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.database import get_db
from app.schemas.menu_schema import (
    MenuCreate,
    MenuUpdate,
    MenuResponse
)
from app.business_logic import menu_service


router = APIRouter(
    prefix="/menus",
    tags=["Menus"]
)


@router.get("/", response_model=list[MenuResponse])
def read_menus(db: Session = Depends(get_db)):
    return menu_service.get_menus(db)


@router.get("/{menu_id}", response_model=MenuResponse)
def read_menu(
    menu_id: int,
    db: Session = Depends(get_db)
):
    try:
        return menu_service.get_menu(db, menu_id)
    except LookupError as error:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=str(error)
        )


@router.post(
    "/",
    response_model=MenuResponse,
    status_code=status.HTTP_201_CREATED
)
def create_menu(
    data: MenuCreate,
    db: Session = Depends(get_db)
):
    try:
        return menu_service.create_menu(db, data)
    except ValueError as error:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(error)
        )


@router.put("/{menu_id}", response_model=MenuResponse)
def update_menu(
    menu_id: int,
    data: MenuUpdate,
    db: Session = Depends(get_db)
):
    try:
        return menu_service.update_menu(db, menu_id, data)
    except LookupError as error:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=str(error)
        )
    except ValueError as error:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(error)
        )


@router.delete("/{menu_id}")
def delete_menu(
    menu_id: int,
    db: Session = Depends(get_db)
):
    try:
        menu_service.delete_menu(db, menu_id)
        return {"message": "Menu berhasil dihapus."}
    except LookupError as error:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=str(error)
        )
