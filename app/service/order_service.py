from fastapi import HTTPException
from sqlalchemy.exc import NoResultFound
from sqlalchemy.orm import Session, selectinload

from app.models.customer import Customer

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
            order = self.db.query(Order).options(selectinload(Order.order_items)).filter(Order.id == order_id).first()

            if not order:
                raise HTTPException(status_code=404, detail="Order not found")
            return order
        except NoResultFound:
            raise HTTPException(status_code=404, detail="Order not found")

    def get_all_orders(self) -> list[Order]:
        return self.db.query(Order).all()

    
    def update_order(self, order_id: str, order_update: OrderUpdate) -> Order:
        order = self.get_order(order_id)
        for key, value in order_update.dict(exclude_unset=True).items():
            setattr(order, key, value)
        self.db.commit()
        self.db.refresh(order)
        return order

    def get_orders_by_customer(self, identification: str) -> list[Order]:
        if not identification:
            raise HTTPException(status_code=400, detail="Identification must be provided")

        customer = self.db.query(Customer).filter(Customer.identification_number == identification).first()
        if not customer:
            raise HTTPException(status_code=404, detail="Customer not found")

        order_items = self.db.query(Order).options(selectinload(Order.order_items)).filter(Order.customer_id == customer.id).all()
        return order_items
    
    