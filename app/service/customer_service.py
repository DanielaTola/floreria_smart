from fastapi import HTTPException
from sqlalchemy.exc import NoResultFound
from sqlalchemy.orm import Session

from ..models.customer import Customer
from ..schemas.customer import (
    CustomerCreate,
    CustomerResponse
)


class CustomerService:
    def __init__(self, db: Session):
        self.db = db

    def create_customer(self, customer_create: CustomerCreate) -> CustomerResponse:
        customer = Customer(
            name=customer_create.name.strip(),
            last_name=customer_create.last_name.strip(),
            email=customer_create.email,
            phone=customer_create.phone,
            address=customer_create.address,
            city=customer_create.city,
            identification_number=customer_create.identification_number,
            status=customer_create.status,
            priority=customer_create.priority,
        )

        try:
            self.db.add(customer)
            self.db.commit()
            self.db.refresh(customer)
        except Exception as e:
            self.db.rollback()
            print(f"Error creating customer: {e}")
            #raise HTTPException(status_code=500, detail=str(e))
            raise HTTPException(status_code=500, detail="Failed to create customer") from e

        return CustomerResponse.from_orm(customer)

    def get_customer(self, identification_number: str) -> CustomerResponse:
        try:
            customer = (
                self.db.query(Customer)
                .filter(Customer.identification_number == identification_number)
                .one()
            )
            return CustomerResponse.from_orm(customer)
        except NoResultFound:
            raise HTTPException(status_code=404, detail="Customer not found")

    def get_all_customers(self) -> list[CustomerResponse]:
        customers = self.db.query(Customer).all()

        return [CustomerResponse.from_orm(customer) for customer in customers]
