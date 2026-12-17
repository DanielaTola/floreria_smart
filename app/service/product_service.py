from fastapi import HTTPException
from sqlalchemy.exc import NoResultFound
from sqlalchemy.orm import Session

from ..models.product import Product
from ..schemas.product import (
    ProductCreate,
    ProductResponse,
    ProductUpdate,
)


class ProductService:
    def __init__(self, db: Session):
        self.db = db

    def create_product(self, product_create: ProductCreate) -> ProductResponse:
        product = Product(**product_create.dict())
        self.db.add(product)
        self.db.commit()
        self.db.refresh(product)
        return ProductResponse.from_orm(product)
    
    
    def get_product(self, product_id: str) -> ProductResponse:
        try:
            product = self.db.query(Product).filter(Product.id == product_id).one()
            return ProductResponse.from_orm(product)
        except NoResultFound:
            raise HTTPException(status_code=404, detail="Product not found")

    def get_all_products(self) -> list[ProductResponse]:
        products = self.db.query(Product).all()
        return [ProductResponse.from_orm(product) for product in products]