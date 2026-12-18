from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

from ..core.database import get_db
from ..schemas.order_item import OrderItemCreate, OrderItemUpdate, OrderItemResponse
from ..service.order_item_service import OrderItemService


router = APIRouter(
    prefix="/order-items",
    tags=["order-items"]
)

@router.post("/", response_model=OrderItemResponse, status_code=status.HTTP_201_CREATED)
def create_order_item(order_item_create: OrderItemCreate, db: Session = Depends(get_db)):
    service = OrderItemService(db)
    return service.create_order_item(order_item_create)

@router.get("/{order_item_id}", response_model=OrderItemResponse)
def get_order_item(order_item_id: str, db: Session = Depends(get_db)):
    service = OrderItemService(db)
    return service.get_order_item(order_item_id)

@router.get("/customer/{customer_id}", response_model=list[OrderItemResponse])
def get_order_items_by_customer(customer_id: str, db: Session = Depends(get_db)):
    service = OrderItemService(db)
    return service.get_order_items_by_customer(customer_id)

@router.put("/{order_item_id}", response_model=OrderItemResponse)
def update_order_item(order_item_id: str, order_item_update: OrderItemUpdate, db: Session = Depends(get_db)):
    service = OrderItemService(db)
    return service.update_order_item(order_item_id, order_item_update)

