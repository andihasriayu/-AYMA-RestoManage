
from sqlalchemy.orm import Session
from app.models.category import Category
from app.schemas.category_schema import CategoryCreate, CategoryUpdate


def get_all_categories(db: Session):
    return db.query(Category).order_by(Category.id.asc()).all()


def get_category_by_id(db: Session, category_id: int):
    return db.query(Category).filter(Category.id == category_id).first()


def create_category(db: Session, category: CategoryCreate):
    db_category = Category(
        name=category.name,
        description=category.description
    )

    db.add(db_category)
    db.commit()
    db.refresh(db_category)

    return db_category


def update_category(
    db: Session,
    category_id: int,
    category_data: CategoryUpdate
):
    db_category = get_category_by_id(db, category_id)

    if not db_category:
        return None

    update_data = category_data.model_dump(exclude_unset=True)

    for key, value in update_data.items():
        setattr(db_category, key, value)

    db.commit()
    db.refresh(db_category)

    return db_category


def delete_category(db: Session, category_id: int):
    db_category = get_category_by_id(db, category_id)

    if not db_category:
        return None

    db.delete(db_category)
    db.commit()

    return db_category
