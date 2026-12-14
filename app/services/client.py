from datetime import date

from fastapi import HTTPException, status
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from app.models.client import Client
from app.repositories.client import ClientRepository
from app.repositories.membership import MembershipRepository
from app.schemas.client import ClientCreate


class ClientService:
    def __init__(self, db: Session):
        self.client_repository = ClientRepository(db)
        self.membership_repository = MembershipRepository(db)

    def create_client(self, data: ClientCreate) -> Client:
        existing_client = self.client_repository.get_by_phone(
            data.phone
        )

        if existing_client:
            raise HTTPException(
                status_code=status.HTTP_409_CONFLICT,
                detail="Client with this phone already exists",
            )

        client = Client(
            name=data.name,
            phone=data.phone,
        )

        try:
            return self.client_repository.create(client)
        except IntegrityError:
            self.client_repository.db.rollback()

            raise HTTPException(
                status_code=status.HTTP_409_CONFLICT,
                detail="Client with this phone already exists",
            )

    def get_client_details(self, client_id: int) -> dict:
        client = self.client_repository.get_by_id(client_id)

        if client is None:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Client not found",
            )

        active_membership = (
            self.membership_repository.get_active_by_client(
                client_id=client_id,
                today=date.today(),
            )
        )

        return {
            "id": client.id,
            "name": client.name,
            "phone": client.phone,
            "active_membership": active_membership,
        }

    def get_client_by_phone(self, phone: str):
        client = self.client_repository.get_by_phone(phone)

        if client is None:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Client not found",
            )

        return client