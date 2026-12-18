
import uuid
from datetime import datetime

from sqlalchemy import Column, DateTime, ForeignKey, String, Float
from sqlalchemy.orm import relationship

from ..core.database import Base

class Order(Base):
    __tablename__ = "orders"

    id = Column(
        String(36),
        primary_key=True,
        index=True,
        default=lambda: str(uuid.uuid4()),
    )
    customer_id = Column(String(36), ForeignKey("customers.id"), nullable=False, index=True)
    price = Column(Float, nullable=False, index=True) 
    order_date = Column(DateTime, nullable=False, default=datetime.utcnow)
    status = Column(String(50), nullable=False, index=True)
    created_at = Column(DateTime, nullable=False, default=datetime.utcnow)
    updated_at = Column(
        DateTime, nullable=False, default=datetime.utcnow, onupdate=datetime.utcnow
    )

    order_items = relationship("OrderItem", back_populates="order", cascade="all, delete-orphan")
    customer = relationship("Customer", back_populates="orders")