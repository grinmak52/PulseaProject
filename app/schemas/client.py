import re

from pydantic import BaseModel, ConfigDict, Field, field_validator

from app.schemas.membership import MembershipResponse


class ClientCreate(BaseModel):
    name: str = Field(min_length=1, max_length=100)
    phone: str = Field(min_length=5, max_length=20)

    @field_validator("name")
    @classmethod
    def validate_name(cls, value: str) -> str:
        value = value.strip()

        if not value:
            raise ValueError("Name cannot be empty")

        return value

    @field_validator("phone")
    @classmethod
    def validate_phone(cls, value: str) -> str:
        value = value.strip()

        if not re.fullmatch(r"\+?[0-9]{5,15}", value):
            raise ValueError("Invalid phone number")

        return value


class ClientResponse(BaseModel):
    id: int
    name: str
    phone: str

    model_config = ConfigDict(from_attributes=True)


class ClientDetailResponse(BaseModel):
    id: int
    name: str
    phone: str
    active_membership: MembershipResponse | None

    model_config = ConfigDict(from_attributes=True)
