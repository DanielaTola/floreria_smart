from datetime import datetime
from enum import Enum
from typing import Optional
from app.schemas.order_item import OrderItemResponse

from pydantic import BaseModel, field_validator


class CustomerStatus(str, Enum):
    active = "active"
    inactive = "inactive"

class OrderCreate(BaseModel):
    customer_id: str
    order_date: datetime
    price: float
    status: CustomerStatus
    order_items: list["OrderItemResponse"] = []

    @field_validator("customer_id")
    def validate_customer_id(cls, value):
        if not value:
            raise ValueError("Customer ID must be provided")
        return value

    @field_validator("order_date")
    def validate_order_date(cls, value):
        if not value:
            raise ValueError("Order date must be provided")
        return value

class OrderUpdate(BaseModel):
    customer_id: Optional[str]
    order_date: Optional[datetime]
    price: Optional[float]
    status: Optional[CustomerStatus]

    @field_validator("customer_id")
    def validate_customer_id(cls, value):
        if value is not None and not value:
            raise ValueError("Customer ID must be provided")
        return value

    @field_validator("order_date")
    def validate_order_date(cls, value):
        if value is not None and not value:
            raise ValueError("Order date must be provided")
        return value

class OrderResponse(BaseModel):
    order_id: str
    customer_id: str
    order_date: datetime
    price: float
    status: CustomerStatus
    order_items: list["OrderItemResponse"]
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True
        use_enum_values = True