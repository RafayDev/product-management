from fastapi import APIRouter, Depends, HTTPException, status
from sqlmodel import Session

from app.crud import products as product_crud
from app.database import get_session
from app.schemas.product import ProductCreate, ProductRead, ProductUpdate

router = APIRouter(prefix="/products", tags=["products"])


@router.get("/", response_model=list[ProductRead])
def list_products(skip: int = 0, limit: int = 100, session: Session = Depends(get_session)):
    return product_crud.get_products(session, skip=skip, limit=limit)


@router.get("/{product_id}", response_model=ProductRead)
def get_product(product_id: int, session: Session = Depends(get_session)):
    product = product_crud.get_product(session, product_id)
    if not product:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Product not found")
    return product


@router.post("/", response_model=ProductRead, status_code=status.HTTP_201_CREATED)
def create_product(product_in: ProductCreate, session: Session = Depends(get_session)):
    return product_crud.create_product(session, product_in)


@router.put("/{product_id}", response_model=ProductRead)
def update_product(
    product_id: int, product_in: ProductUpdate, session: Session = Depends(get_session)
):
    product = product_crud.get_product(session, product_id)
    if not product:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Product not found")
    return product_crud.update_product(session, product, product_in)


@router.delete("/{product_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_product(product_id: int, session: Session = Depends(get_session)):
    product = product_crud.get_product(session, product_id)
    if not product:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Product not found")
    product_crud.delete_product(session, product)
