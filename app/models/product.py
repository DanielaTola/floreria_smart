
import uuid
from datetime import datetime

from sqlalchemy import Column, DateTime, Double, String, Text
from sqlalchemy.orm import relationship

from ..core.database import Base


class Product(Base):
    __tablename__ = "products"

    id = Column(
        String(36),
        primary_key=True,
        index=True,
        default=lambda: str(uuid.uuid4()),
    )
    name = Column(String(255), nullable=False, index=True)
    description = Column(Text, nullable=True)
    price = Column(Double, nullable=False, index=True)
    status = Column(String(50), nullable=False, index=True)
    created_at = Column(DateTime, nullable=False, default=datetime.utcnow)
    updated_at = Column(
        DateTime, nullable=False, default=datetime.utcnow, onupdate=datetime.utcnow
    )
    image_url = Column(String(255), nullable=True, index=True)

    order_items = relationship("OrderItem", back_populates="product", cascade="all, delete-orphan")