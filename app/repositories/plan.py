from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models.plan import Plan


class PlanRepository:
    def __init__(self, db: Session):
        self.db = db

    def get_all(self) -> list[Plan]:
        statement = select(Plan).order_by(Plan.id)
        return list(self.db.scalars(statement).all())

    def get_by_id(self, plan_id: int) -> Plan | None:
        return self.db.get(Plan, plan_id)