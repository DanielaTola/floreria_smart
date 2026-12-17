from fastapi import HTTPException
from sqlalchemy.exc import NoResultFound
from sqlalchemy.orm import Session

from ..models.client import Client
from ..schemas.client import (
    ClientCreate,
    ClientPriority,
    ClientResponse,
    ClientStatus,
    ClientUpdate,
)


class ClientService:
    def __init__(self, db: Session):
        self.db = db

    def create_client(self, client_create: ClientCreate) -> ClientResponse:
        client = Client(
            name=client_create.name.strip(),
            last_name=client_create.last_name.strip(),
            email=client_create.email,
            phone=client_create.phone,
            address=client_create.address,
            city=client_create.city,
            identification_number=client_create.identification_number,
            status=client_create.status,
            priority=client_create.priority,
        )

        try:
            self.db.add(client)
            self.db.commit()
            self.db.refresh(client)
        except Exception as e:
            self.db.rollback()
            print(f"Error creating client: {e}")
            #raise HTTPException(status_code=500, detail=str(e))
            raise HTTPException(status_code=500, detail="Failed to create client") from e

        return ClientResponse.from_orm(client)

    def get_client(self, identification_number: str) -> ClientResponse:
        try:
            client = (
                self.db.query(Client)
                .filter(Client.identification_number == identification_number)
                .one()
            )
            return ClientResponse.from_orm(client)
        except NoResultFound:
            raise HTTPException(status_code=404, detail="Client not found")

    def get_all_clients(self) -> list[ClientResponse]:
        clients = self.db.query(Client).all()

        return [ClientResponse.from_orm(client) for client in clients]
