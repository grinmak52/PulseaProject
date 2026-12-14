from pydantic import BaseModel, ConfigDict


class PlanResponse(BaseModel):
    id: int
    name: str
    sessions_count: int | None
    duration_days: int
    price: int

    model_config = ConfigDict(from_attributes=True)
