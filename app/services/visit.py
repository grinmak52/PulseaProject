from datetime import date

from fastapi import HTTPException, status
from sqlalchemy.orm import Session

from app.models.visit import Visit
from app.repositories.client import ClientRepository
from app.repositories.membership import MembershipRepository
from app.repositories.visit import VisitRepository


class VisitService:
    def __init__(self, db: Session):
        self.db = db
        self.client_repository = ClientRepository(db)
        self.membership_repository = MembershipRepository(db)
        self.visit_repository = VisitRepository(db)

    def create_visit(self, client_id: int) -> dict:
        # Проверяем существование клиента
        client = self.client_repository.get_by_id(client_id)

        if client is None:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Client not found",
            )

        # Ищем активный абонемент
        membership = self.membership_repository.get_active_by_client(
            client_id=client_id,
            today=date.today(),
        )

        if membership is None:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Нет активного абонемента",
            )

        # Списываем одно занятие, если абонемент не безлимитный
        if membership.remaining_sessions is not None:
            membership.remaining_sessions -= 1

        visit = Visit(
            client_id=client_id,
            membership_id=membership.id,
        )

        try:
            self.visit_repository.create(visit)
            self.db.commit()
            self.db.refresh(visit)
        except Exception:
            self.db.rollback()
            raise

        return {
            "id": visit.id,
            "client_id": visit.client_id,
            "membership_id": visit.membership_id,
            "visited_at": visit.visited_at,
            "remaining_sessions": membership.remaining_sessions,
        }

    def get_visit_history(self, client_id: int) -> list[Visit]:
        client = self.client_repository.get_by_id(client_id)

        if client is None:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Client not found",
            )

        return self.visit_repository.get_by_client(client_id)