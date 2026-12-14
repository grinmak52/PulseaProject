from datetime import date, timedelta

from fastapi import HTTPException, status
from sqlalchemy.orm import Session

from app.models.membership import Membership
from app.repositories.client import ClientRepository
from app.repositories.plan import PlanRepository
from app.repositories.membership import MembershipRepository
from app.schemas.membership import MembershipCreate


class MembershipService:
    def __init__(self, db: Session):
        self.client_repository = ClientRepository(db)
        self.plan_repository = PlanRepository(db)
        self.membership_repository = MembershipRepository(db)

    def purchase_membership(
        self,
        client_id: int,
        data: MembershipCreate,
    ) -> Membership:
        # Проверяем существование клиента
        client = self.client_repository.get_by_id(client_id)

        if client is None:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Client not found",
            )

        # Проверяем существование тарифа
        plan = self.plan_repository.get_by_id(data.plan_id)

        if plan is None:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Plan not found",
            )

        today = date.today()

        # Проверяем, есть ли у клиента активный абонемент
        active_membership = self.membership_repository.get_active_by_client(
            client_id=client_id,
            today=today,
        )

        if active_membership is not None:
            raise HTTPException(
                status_code=status.HTTP_409_CONFLICT,
                detail="Client already has an active membership",
            )

        # Рассчитываем срок действия абонемента
        end_date = today + timedelta(days=plan.duration_days)

        membership = Membership(
            client_id=client_id,
            plan_id=plan.id,
            start_date=today,
            end_date=end_date,
            remaining_sessions=plan.sessions_count,
        )

        return self.membership_repository.create(membership)