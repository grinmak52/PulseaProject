from datetime import date

from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models.membership import Membership


class MembershipRepository:
    def __init__(self, db: Session):
        self.db = db

    def get_active_by_client(
        self,
        client_id: int,
        today: date,
    ) -> Membership | None:
        statement = (
            select(Membership)
            .where(
                Membership.client_id == client_id,
                Membership.end_date >= today,
                (
                    Membership.remaining_sessions.is_(None)
                    | (Membership.remaining_sessions > 0)
                ),
            )
            .order_by(Membership.id.desc())
            .limit(1)
        )

        return self.db.scalar(statement)

    def create(self, membership: Membership) -> Membership:
        self.db.add(membership)
        self.db.commit()
        self.db.refresh(membership)

        return membership