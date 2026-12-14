from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

from app.db.session import get_db
from app.schemas.client import (
    ClientCreate,
    ClientResponse,
    ClientDetailResponse,
)
from app.services.client import ClientService

router = APIRouter(
    prefix="/clients",
    tags=["Clients"],
)


@router.get(
    "/{client_id}",
    response_model=ClientDetailResponse,
    status_code=status.HTTP_200_OK,
)
def get_client(
        client_id: int,
        db: Session = Depends(get_db),
):
    service = ClientService(db)
    return service.get_client_details(client_id)


@router.post(
    "",
    response_model=ClientResponse,
    status_code=status.HTTP_201_CREATED,
)
def create_client(
        data: ClientCreate,
        db: Session = Depends(get_db),
):
    service = ClientService(db)
    return service.create_client(data)


@router.get("", response_model=ClientResponse, status_code=200)
def get_client_by_phone(
        phone: str,
        db: Session = Depends(get_db),
):
    service = ClientService(db)
    return service.get_client_by_phone(phone)
