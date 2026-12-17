from fastapi import APIRouter, Depends, status
from fastapi.responses import Response
from sqlalchemy.orm import Session

from ..core.database import get_db
from ..models.product import Product
from ..schemas.product import ProductCreate, ProductUpdate, ProductResponse
from ..service.product_service import ProductService


router = APIRouter(
    prefix="/products",
    tags=["products"]
)

@router.post("/", response_model=ProductResponse, status_code=status.HTTP_201_CREATED)
def create_product(
    product_create: ProductCreate,
    db: Session = Depends(get_db)
):
    service = ProductService(db)
    return service.create_product(product_create)   

@router.get("/{product_id}", response_model=ProductResponse)
def get_product(
    product_id: str,
    db: Session = Depends(get_db)
):
    service = ProductService(db)
    return service.get_product(product_id)

@router.get("/", response_model=list[ProductResponse])
def get_all_products(
    db: Session = Depends(get_db)
):
    service = ProductService(db)
    return service.get_all_products()
