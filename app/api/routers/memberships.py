from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

from app.db.session import get_db
from app.schemas.membership import MembershipCreate, MembershipResponse
from app.services.membership import MembershipService


router = APIRouter(
    prefix="/clients/{client_id}/memberships",
    tags=["Memberships"],
)


@router.post(
    "",
    response_model=MembershipResponse,
    status_code=status.HTTP_201_CREATED,
)
def purchase_membership(
    client_id: int,
    data: MembershipCreate,
    db: Session = Depends(get_db),
):
    service = MembershipService(db)
    return service.purchase_membership(client_id, data)