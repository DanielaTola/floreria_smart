from datetime import datetime
from enum import Enum
from typing import Optional

from pydantic import BaseModel, field_validator


class CustomerStatus(str, Enum):
    active = "active"
    inactive = "inactive"


class CustomerPriority(str, Enum):
    low = "low"
    medium = "medium"
    high = "high"


class CustomerCreate(BaseModel):
    name: str | None = None
    last_name: str | None = None
    email: str | None = None
    phone: str | None = None
    address: str | None = None
    city: str | None = None
    identification_number: str | None = None
    status: CustomerStatus | None = None
    priority: CustomerPriority | None = None

    @field_validator("name")
    @classmethod
    def name_not_empty(cls, v):
        if v is not None and not v.strip():
            raise ValueError("name cannot be empty")
        return v.strip() if v else v


class CustomerUpdate(BaseModel):
    name: str | None = None
    last_name: str | None = None
    email: str | None = None
    phone: str | None = None
    address: str | None = None
    city: str | None = None
    identification_number: str | None = None
    status: CustomerStatus | None = None
    priority: CustomerPriority | None = None

    @field_validator("name")
    @classmethod
    def name_not_empty(cls, v):
        if v is not None and not v.strip():
            raise ValueError("name cannot be empty")
        return v.strip() if v else v


class CustomerResponse(BaseModel):
    id: str
    name: str
    last_name: str
    email: Optional[str]
    phone: Optional[str]
    address: Optional[str]
    city: Optional[str]
    identification_number: Optional[str]
    status: str
    priority: str
    created_at: datetime
    updated_at: datetime 

    class Config:
        from_attributes = True
        use_enum_values = True