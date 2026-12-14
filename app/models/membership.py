from datetime import date
from typing import TYPE_CHECKING

from sqlalchemy import Date, ForeignKey, Integer
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.db.base import Base

if TYPE_CHECKING:
    from app.models.client import Client
    from app.models.plan import Plan
    from app.models.visit import Visit


class Membership(Base):
    __tablename__ = "memberships"

    id: Mapped[int] = mapped_column(
        primary_key=True,
    )

    client_id: Mapped[int] = mapped_column(
        ForeignKey("clients.id"),
        nullable=False,
        index=True,
    )

    plan_id: Mapped[int] = mapped_column(
        ForeignKey("plans.id"),
        nullable=False,
    )

    start_date: Mapped[date] = mapped_column(
        Date,
        nullable=False,
    )

    end_date: Mapped[date] = mapped_column(
        Date,
        nullable=False,
    )

    remaining_sessions: Mapped[int | None] = mapped_column(
        Integer,
        nullable=True,
    )

    client: Mapped["Client"] = relationship(
        back_populates="memberships",
    )

    plan: Mapped["Plan"] = relationship(
        back_populates="memberships",
    )

    visits: Mapped[list["Visit"]] = relationship(
        back_populates="membership",
    )
