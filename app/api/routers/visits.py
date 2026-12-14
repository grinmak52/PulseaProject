from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

from app.db.session import get_db
from app.schemas.visit import VisitResponse, VisitHistoryResponse
from app.services.visit import VisitService


router = APIRouter(
    prefix="/clients/{client_id}/visits",
    tags=["Visits"],
)


@router.post(
    "",
    response_model=VisitResponse,
    status_code=status.HTTP_201_CREATED,
)
def create_visit(
    client_id: int,
    db: Session = Depends(get_db),
):
    service = VisitService(db)
    return service.create_visit(client_id)


@router.get(
    "",
    response_model=list[VisitHistoryResponse],
    status_code=status.HTTP_200_OK,
)
def get_visit_history(
    client_id: int,
    db: Session = Depends(get_db),
):
    service = VisitService(db)
    return service.get_visit_history(client_id)