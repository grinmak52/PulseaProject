from typing import TYPE_CHECKING
from datetime import datetime

from sqlalchemy import DateTime, ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.db.base import Base

if TYPE_CHECKING:
    from app.models.membership import Membership
    from app.models.client import Client


class Visit(Base):
    __tablename__ = "visits"

    id: Mapped[int] = mapped_column(
        primary_key=True,
    )

    client_id: Mapped[int] = mapped_column(
        ForeignKey("clients.id"),
        nullable=False,
        index=True,
    )

    membership_id: Mapped[int] = mapped_column(
        ForeignKey("memberships.id"),
        nullable=False,
    )

    visited_at: Mapped[datetime] = mapped_column(
        DateTime,
        nullable=False,
        default=datetime.now,
    )

    client: Mapped["Client"] = relationship(
        back_populates="visits",
    )

    membership: Mapped["Membership"] = relationship(
        back_populates="visits",
    )
