from datetime import date

from pydantic import BaseModel, ConfigDict, Field


class MembershipCreate(BaseModel):
    plan_id: int = Field(gt=0)


class MembershipResponse(BaseModel):
    id: int
    plan_id: int
    start_date: date
    end_date: date
    remaining_sessions: int | None

    model_config = ConfigDict(from_attributes=True)