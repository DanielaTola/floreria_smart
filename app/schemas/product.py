from datetime import datetime
from enum import Enum
from typing import Optional

from pydantic import BaseModel, field_validator

class ProductStatus(str, Enum):
    active = "active"
    inactive = "inactive"

class ProductCreate(BaseModel):
    name: str | None = None
    description: str | None = None
    price: float | None = None
    status: ProductStatus | None = None
    image_url: str | None = None

    @field_validator("name")
    @classmethod
    def name_not_empty(cls, v):
        if v is not None and not v.strip():
            raise ValueError("name cannot be empty")
        return v.strip() if v else v

class ProductUpdate(BaseModel):
    name: str | None = None
    description: str | None = None
    price: float | None = None
    status: ProductStatus | None = None
    image_url: str | None = None

class ProductResponse(BaseModel):
    id: str
    name: str
    description: str | None
    price: float
    status: ProductStatus
    image_url: str | None
    created_at: datetime
    updated_at: datetime    

    class Config:
        from_attributes = True
        use_enum_values = True
