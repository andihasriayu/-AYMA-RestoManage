
from sqlalchemy.orm import Session

from app.models.category import Category
from app.schemas.category_schema import (
    CategoryCreate,
    CategoryUpdate
)
from app.data_access import category_repository
from app.exceptions.business_exceptions import (
    ResourceNotFoundError,
    InvalidCategoryError
)


def get_categories(db: Session):
    return category_repository.get_all_categories(db)


def get_category(db: Session, category_id: int):
    category = category_repository.get_category_by_id(
        db, category_id
    )

    if not category:
        raise ResourceNotFoundError("Kategori tidak ditemukan.")

    return category


def create_category(db: Session, data: CategoryCreate):
    name = data.name.strip()

    if len(name) < 3:
        raise InvalidCategoryError(
            "Nama kategori minimal 3 karakter."
        )

    existing = db.query(Category).filter(
        Category.name.ilike(name)
    ).first()

    if existing:
        raise InvalidCategoryError(
            "Nama kategori sudah digunakan."
        )

    clean_data = CategoryCreate(
        name=name,
        description=data.description
    )

    return category_repository.create_category(
        db, clean_data
    )


def update_category(
    db: Session,
    category_id: int,
    data: CategoryUpdate
):
    get_category(db, category_id)

    update_data = data.model_dump(exclude_unset=True)

    if "name" in update_data and update_data["name"] is not None:
        name = update_data["name"].strip()

        if len(name) < 3:
            raise InvalidCategoryError(
                "Nama kategori minimal 3 karakter."
            )

        existing = db.query(Category).filter(
            Category.name.ilike(name),
            Category.id != category_id
        ).first()

        if existing:
            raise InvalidCategoryError(
                "Nama kategori sudah digunakan."
            )

        update_data["name"] = name

    clean_data = CategoryUpdate(**update_data)

    return category_repository.update_category(
        db, category_id, clean_data
    )


def delete_category(db: Session, category_id: int):
    category = get_category(db, category_id)

    if category.menus:
        raise InvalidCategoryError(
            "Kategori tidak dapat dihapus karena masih memiliki menu."
        )

    return category_repository.delete_category(
        db, category_id
    )
