# noqa: CPY001
from typing import TYPE_CHECKING

from backend.src.core.base.models import OrmModel
from sqlalchemy import Boolean, ForeignKey, Integer, Numeric, String
from sqlalchemy.orm import Mapped, mapped_column, relationship

if TYPE_CHECKING:
    from backend.src.modules.offices.repository import Office
    from backend.src.modules.schedule.models import Schedule
    from backend.src.modules.seats.models import Seat


class Hall(OrmModel):
    """Модель зала."""

    __tablename__ = "halls"

    id: Mapped[int] = mapped_column(
        primary_key=True,
        autoincrement=True,
        nullable=False,
    )
    title: Mapped[str] = mapped_column(
        String(50),
        unique=True,
        nullable=False,
    )
    price_factor: Mapped[float] = mapped_column(
        Numeric(precision=3, scale=2),
        nullable=False,
        default=1.0,
    )
    columns: Mapped[int] = mapped_column(
        Integer,
        nullable=False,
        default=1,
    )
    rows: Mapped[int] = mapped_column(
        Integer,
        nullable=False,
        default=1,
    )
    active: Mapped[bool] = mapped_column(
        Boolean,
        default=True,
        nullable=False,
    )
    office_id: Mapped[int] = mapped_column(
        ForeignKey("offices.id", ondelete="CASCADE"),
        nullable=False,
    )
    office: Mapped["Office"] = relationship(
        back_populates="halls",
    )
    seats: Mapped[list["Seat"]] = relationship(
        "Seat",
        back_populates="hall",
    )
    schedule: Mapped[list["Schedule"]] = relationship(
        "Schedule",
        back_populates="hall",
    )
