
from sqlalchemy.orm import Session

from app.models.menu import Menu
from app.schemas.menu_schema import MenuCreate, MenuUpdate


def get_all_menus(db: Session):
    return db.query(Menu).order_by(Menu.id.asc()).all()


def get_menu_by_id(db: Session, menu_id: int):
    return db.query(Menu).filter(Menu.id == menu_id).first()


def create_menu(db: Session, menu: MenuCreate):
    db_menu = Menu(
        category_id=menu.category_id,
        name=menu.name,
        description=menu.description,
        price=menu.price,
        is_available=True
    )

    db.add(db_menu)
    db.commit()
    db.refresh(db_menu)

    return db_menu


def update_menu(
    db: Session,
    menu_id: int,
    menu_data: MenuUpdate
):
    db_menu = get_menu_by_id(db, menu_id)

    if not db_menu:
        return None

    update_data = menu_data.model_dump(exclude_unset=True)

    for key, value in update_data.items():
        setattr(db_menu, key, value)

    db.commit()
    db.refresh(db_menu)

    return db_menu


def delete_menu(db: Session, menu_id: int):
    db_menu = get_menu_by_id(db, menu_id)

    if not db_menu:
        return None

    db.delete(db_menu)
    db.commit()

    return db_menu
