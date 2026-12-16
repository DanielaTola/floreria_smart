from fastapi import APIRouter, Depends, status
from fastapi.responses import Response
from sqlalchemy.orm import Session

from ..core.database import get_db
from ..models.client import Client
from ..schemas.client import ClientCreate, ClientUpdate, ClientResponse
from ..service.client_service import ClientService

router = APIRouter(
    prefix="/clients",
    tags=["clients"]
)

@router.post("/", response_model=ClientResponse, status_code=status.HTTP_201_CREATED)
def create_client(client_create: ClientCreate, db: Session = Depends(get_db)):
    service = ClientService(db)
    return service.create_client(client_create)

@router.get("/{client_id}", response_model=ClientResponse)
def get_client(client_id: str, db: Session = Depends(get_db)):
    service = ClientService(db)
    return service.get_client(client_id)

@router.get("/", response_model=list[ClientResponse])
def get_all_clients(db: Session = Depends(get_db)):
    service = ClientService(db)
    return service.get_all_clients()
