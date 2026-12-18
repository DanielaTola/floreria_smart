from fastapi import HTTPException
from sqlalchemy.exc import NoResultFound
from sqlalchemy.orm import Session

from ..models.order_item import OrderItem
from ..schemas.order_item import (
    OrderItemCreate,
    OrderItemResponse,
    OrderItemUpdate
)


class OrderItemService:
    def __init__(self, db: Session):
        self.db = db

    def create_order_item(self, order_item_create: OrderItemCreate) -> OrderItemResponse:
        order_item = OrderItem(
            order_id=order_item_create.order_id,
            product_id=order_item_create.product_id,
            customer_id=order_item_create.customer_id,
            quantity=order_item_create.quantity,
            price=order_item_create.price
        )
        self.db.add(order_item)
        self.db.commit()
        self.db.refresh(order_item)
        return OrderItemResponse.from_orm(order_item)
    
    def update_order_item(self, order_item_id: str, order_item_update: OrderItemUpdate) -> OrderItemResponse:
        order_item = self.db.query(OrderItem).filter(OrderItem.id == order_item_id).first()
        if not order_item:
            raise HTTPException(status_code=404, detail="Order item not found")
        if order_item_update.quantity is not None:
            order_item.quantity = order_item_update.quantity
        if order_item_update.price is not None:
            order_item.price = order_item_update.price
        self.db.commit()
        self.db.refresh(order_item)
        return OrderItemResponse.from_orm(order_item)

    def get_order_item(self, order_item_id: str) -> OrderItemResponse:
        order_item = self.db.query(OrderItem).filter(OrderItem.id == order_item_id).first()
        if not order_item:
            raise HTTPException(status_code=404, detail="Order item not found")
        return OrderItemResponse.from_orm(order_item)

    def get_order_items_by_customer(self, customer_id: str) -> list[OrderItemResponse]: 
        order_items = self.db.query(OrderItem).filter(OrderItem.customer_id == customer_id).all()
        return [OrderItemResponse.from_orm(order_item) for order_item in order_items]   