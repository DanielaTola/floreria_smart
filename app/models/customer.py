
import uuid
from datetime import datetime

from sqlalchemy import Column, DateTime, String
from sqlalchemy.orm import relationship 
from ..core.database import Base


class Customer(Base):
    __tablename__ = "customers"

    id = Column(
        String(36),
        primary_key=True,
        index=True,
        default=lambda: str(uuid.uuid4()),
    )
    name = Column(String(255), nullable=False, index=True)
    last_name = Column(String(255), nullable=False, index=True)
    email = Column(String(255), nullable=False, index=True)
    phone = Column(String(20), nullable=True, index=True)
    address = Column(String(255), nullable=True, index=True)
    city = Column(String(255), nullable=True, index=True)
    status = Column(String(50), nullable=False, index=True)
    priority = Column(String(50), nullable=False, index=True)
    identification_number = Column(String(10), nullable=True, index=True)
    created_at = Column(DateTime, nullable=False, default=datetime.utcnow)
    updated_at = Column(
        DateTime, nullable=False, default=datetime.utcnow, onupdate=datetime.utcnow
    )

    orders = relationship("Order", back_populates="customer")
    order_items = relationship("OrderItem", back_populates="customer")
