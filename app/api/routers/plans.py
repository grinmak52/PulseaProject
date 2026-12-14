from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.db.session import get_db
from app.schemas.plan import PlanResponse
from app.services.plan import PlanService


router = APIRouter(
    prefix="/plans",
    tags=["Plans"],
)


@router.get(
    "",
    response_model=list[PlanResponse],
    status_code=200,
)
def get_plans(
    db: Session = Depends(get_db),
):
    service = PlanService(db)

    return service.get_all_plans()
