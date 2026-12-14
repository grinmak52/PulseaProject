from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models.visit import Visit


class VisitRepository:
    def __init__(self, db: Session):
        self.db = db

    def create(self, visit: Visit) -> Visit:
        self.db.add(visit)
        self.db.flush()
        return visit

    def get_by_client(self, client_id: int) -> list[Visit]:
        statement = (
            select(Visit)
            .where(Visit.client_id == client_id)
            .order_by(Visit.visited_at.desc())
        )

        return list(self.db.scalars(statement).all())