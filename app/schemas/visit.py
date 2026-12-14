from datetime import datetime

from pydantic import BaseModel


class VisitResponse(BaseModel):
    id: int
    client_id: int
    membership_id: int
    visited_at: datetime
    remaining_sessions: int | None


class VisitHistoryResponse(BaseModel):
    id: int
    client_id: int
    membership_id: int
    visited_at: datetime