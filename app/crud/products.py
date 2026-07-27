from datetime import datetime
from typing import Optional

from sqlmodel import Session, select

from app.models.product import Product
from app.schemas.product import ProductCreate, ProductUpdate


def get_product(session: Session, product_id: int) -> Optional[Product]:
    return session.get(Product, product_id)


def get_products(session: Session, skip: int = 0, limit: int = 100) -> list[Product]:
    statement = select(Product).offset(skip).limit(limit)
    return list(session.exec(statement).all())


def create_product(session: Session, product_in: ProductCreate) -> Product:
    product = Product.model_validate(product_in)
    session.add(product)
    session.commit()
    session.refresh(product)
    return product


def update_product(
    session: Session, product: Product, product_in: ProductUpdate
) -> Product:
    update_data = product_in.model_dump(exclude_unset=True)
    for key, value in update_data.items():
        setattr(product, key, value)
    product.updated_at = datetime.utcnow()
    session.add(product)
    session.commit()
    session.refresh(product)
    return product


def delete_product(session: Session, product: Product) -> None:
    session.delete(product)
    session.commit()
