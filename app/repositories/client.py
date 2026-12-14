from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models.client import Client


class ClientRepository:
    def __init__(self, db: Session):
        self.db = db

    def get_by_phone(self, phone: str) -> Client | None:
        statement = select(Client).where(
            Client.phone == phone
        )

        return self.db.scalar(statement)

    def get_by_id(self, client_id: int) -> Client | None:
        return self.db.get(Client, client_id)

    def create(self, client: Client) -> Client:
        self.db.add(client)
        self.db.commit()
        self.db.refresh(client)

        return client
