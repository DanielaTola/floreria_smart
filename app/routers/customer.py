from fastapi import APIRouter, Depends, status
from fastapi.responses import Response
from sqlalchemy.orm import Session

from ..core.database import get_db
from ..models.customer import Customer
from ..schemas.customer import CustomerCreate, CustomerUpdate, CustomerResponse
from ..service.customer_service import CustomerService

router = APIRouter(
    prefix="/customers",
    tags=["customers"]
)

@router.post("/", response_model=CustomerResponse, status_code=status.HTTP_201_CREATED)
def create_customer(customer_create: CustomerCreate, db: Session = Depends(get_db)):
    service = CustomerService(db)
    return service.create_customer(customer_create)

@router.get("/{ident}", response_model=CustomerResponse)
def get_customer(ident: str, db: Session = Depends(get_db)):
    service = CustomerService(db)
    return service.get_customer(ident)

@router.get("/", response_model=list[CustomerResponse])
def get_all_customers(db: Session = Depends(get_db)):
    service = CustomerService(db)
    return service.get_all_customers()
