from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

from ..core.database import get_db
from ..schemas.order import OrderCreate, OrderUpdate, OrderResponse
from ..service.order_service import OrderService

router = APIRouter(
    prefix="/orders",
    tags=["orders"]
)

@router.post("/", response_model=OrderResponse, status_code=status.HTTP_201_CREATED)
def create_order(order_create: OrderCreate, db: Session = Depends(get_db)):
    service = OrderService(db)
    return service.create_order(order_create)

@router.get("/{order_id}", response_model=OrderResponse)
def get_order(order_id: str, db: Session = Depends(get_db)):
    service = OrderService(db)
    return service.get_order(order_id)

@router.get("/customer/{identification}", response_model=list[OrderResponse])
def get_orders_by_customer(identification: str, db: Session = Depends(get_db)):
    service = OrderService(db)
    return service.get_orders_by_customer(identification)

@router.put("/{order_id}", response_model=OrderResponse)
def update_order(order_id: str, order_update: OrderUpdate, db: Session = Depends(get_db)):
    service = OrderService(db)
    return service.update_order(order_id, order_update)