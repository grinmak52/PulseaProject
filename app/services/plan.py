from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models.plan import Plan
from app.repositories.plan import PlanRepository

DEFAULT_PLANS = [
    {
        "id": 1,
        "name": "Разовое",
        "sessions_count": 1,
        "duration_days": 7,
        "price": 1000,
    },
    {
        "id": 2,
        "name": "8 занятий",
        "sessions_count": 8,
        "duration_days": 30,
        "price": 6000,
    },
    {
        "id": 3,
        "name": "Безлимит",
        "sessions_count": None,
        "duration_days": 30,
        "price": 9000,
    },
]


class PlanService:
    def __init__(self, db: Session):
        self.repository = PlanRepository(db)

    def get_all_plans(self):
        return self.repository.get_all()


def create_default_plans(db: Session) -> None:
    existing_plans = db.scalars(select(Plan)).all()

    if existing_plans:
        return

    plans = [
        Plan(**plan_data)
        for plan_data in DEFAULT_PLANS
    ]

    db.add_all(plans)
    db.commit()
