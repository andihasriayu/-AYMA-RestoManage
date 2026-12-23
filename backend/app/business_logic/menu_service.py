
from sqlalchemy.orm import Session

from app.models.menu import Menu
from app.models.category import Category
from app.schemas.menu_schema import MenuCreate, MenuUpdate
from app.data_access import menu_repository
from app.exceptions.business_exceptions import (
    ResourceNotFoundError,
    InvalidMenuError
)


def get_menus(db: Session):
    return menu_repository.get_all_menus(db)


def get_menu(db: Session, menu_id: int):
    menu = menu_repository.get_menu_by_id(db, menu_id)

    if not menu:
        raise ResourceNotFoundError("Menu tidak ditemukan.")

    return menu


def create_menu(db: Session, data: MenuCreate):
    name = data.name.strip()

    if len(name) < 3:
        raise InvalidMenuError(
            "Nama menu minimal 3 karakter."
        )

    if data.price <= 0:
        raise InvalidMenuError(
            "Harga menu harus lebih dari 0."
        )

    category = db.query(Category).filter(
        Category.id == data.category_id
    ).first()

    if not category:
        raise InvalidMenuError(
            "Kategori yang dipilih tidak ditemukan."
        )

    existing = db.query(Menu).filter(
        Menu.name.ilike(name)
    ).first()

    if existing:
        raise InvalidMenuError(
            "Nama menu sudah digunakan."
        )

    clean_data = MenuCreate(
        category_id=data.category_id,
        name=name,
        description=data.description,
        price=data.price
    )

    return menu_repository.create_menu(db, clean_data)


def update_menu(
    db: Session,
    menu_id: int,
    data: MenuUpdate
):
    get_menu(db, menu_id)

    update_data = data.model_dump(exclude_unset=True)

    if "name" in update_data and update_data["name"] is not None:
        name = update_data["name"].strip()

        if len(name) < 3:
            raise InvalidMenuError(
                "Nama menu minimal 3 karakter."
            )

        existing = db.query(Menu).filter(
            Menu.name.ilike(name),
            Menu.id != menu_id
        ).first()

        if existing:
            raise InvalidMenuError(
                "Nama menu sudah digunakan."
            )

        update_data["name"] = name

    if "price" in update_data and update_data["price"] is not None:
        if update_data["price"] <= 0:
            raise InvalidMenuError(
                "Harga menu harus lebih dari 0."
            )

    if "category_id" in update_data and update_data["category_id"] is not None:
        category = db.query(Category).filter(
            Category.id == update_data["category_id"]
        ).first()

        if not category:
            raise InvalidMenuError(
                "Kategori yang dipilih tidak ditemukan."
            )

    clean_data = MenuUpdate(**update_data)

    return menu_repository.update_menu(
        db, menu_id, clean_data
    )


def delete_menu(db: Session, menu_id: int):
    get_menu(db, menu_id)

    return menu_repository.delete_menu(db, menu_id)
