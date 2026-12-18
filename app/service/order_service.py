from fastapi import HTTPException
from sqlalchemy.exc import NoResultFound
from sqlalchemy.orm import Session

from ..models.order import Order
from ..schemas.order import OrderCreate, OrderUpdate

class OrderService:
    def __init__(self, db: Session):
        self.db = db
    def create_order(self, order_create: OrderCreate) -> Order:
        order = Order(**order_create.dict())
        self.db.add(order)
        self.db.commit()
        self.db.refresh(order)
        return order

    def get_order(self, order_id: str) -> Order:
        try:
            return self.db.query(Order).filter(Order.id == order_id).one()
        except NoResultFound:
            raise HTTPException(status_code=404, detail="Order not found")

    def update_order(self, order_id: str, order_update: OrderUpdate) -> Order:
        order = self.get_order(order_id)
        for key, value in order_update.dict(exclude_unset=True).items():
            setattr(order, key, value)
        self.db.commit()
        self.db.refresh(order)
        return order

    def get_orders_by_customer(self, customer_id: str) -> list[Order]:
        return self.db.query(Order).filter(Order.customer_id == customer_id).all()  
    