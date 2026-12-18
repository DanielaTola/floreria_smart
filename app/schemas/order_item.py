from datetime import datetime
from enum import Enum
from typing import Optional

from pydantic import BaseModel, field_validator

class OrderItemCreate(BaseModel):
    order_id: str
    product_id: str
    customer_id: str
    quantity: int
    price: float

    @field_validator("quantity")
    def validate_quantity(cls, value):
        if value <= 0:
            raise ValueError("Quantity must be greater than 0")
        return value

    @field_validator("price")
    def validate_price(cls, value):
        if not value or value <= 0:
            raise ValueError("Price must be greater than 0")
        return value
    @field_validator("customer_id")
    def validate_customer_id(cls, value):
        if not value:
            raise ValueError("Customer ID must be provided")
        return value

    @field_validator("order_id")
    def validate_order_id(cls, value):
        if not value:
            raise ValueError("Order ID must be provided")
        return value

    @field_validator("product_id")
    def validate_product_id(cls, value):
        if not value:
            raise ValueError("Product ID must be provided")
        return value
    @field_validator("quantity")
    def validate_quantity_positive(cls, value):
        if value <= 0:
            raise ValueError("Quantity must be greater than 0")
        return value


class OrderItemUpdate(BaseModel):
    quantity: Optional[int]
    price: Optional[float]

    @field_validator("quantity")
    def validate_quantity(cls, value):
        if value is not None and value <= 0:
            raise ValueError("Quantity must be greater than 0")
        return value

    @field_validator("price")
    def validate_price(cls, value):
        if value is not None and float(value) <= 0:
            raise ValueError("Price must be greater than 0")
        return value


class OrderItemResponse(BaseModel):
    order_id: str
    product_id: str
    customer_id: str
    quantity: int
    price: float
    created_at: datetime
    updated_at: datetime

    class Config:
        orm_mode = True
    
    