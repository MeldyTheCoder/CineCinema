# noqa: CPY001
from typing import TYPE_CHECKING

from backend.src.core.base.models import OrmModel
from sqlalchemy import ForeignKey, Integer
from sqlalchemy.orm import Mapped, mapped_column, relationship

if TYPE_CHECKING:
    from backend.src.modules.films.models import Film
    from backend.src.modules.halls.models import Hall
    from backend.src.modules.orders.models import Order


class Schedule(OrmModel):
    """Модель расписания."""

    __tablename__ = "schedule"

    id: Mapped[int] = mapped_column(
        primary_key=True,
        autoincrement=True,
        nullable=False,
    )
    hall_id: Mapped[int] = mapped_column(
        ForeignKey("halls.id", ondelete="CASCADE"),
        nullable=False,
    )
    hall: Mapped["Hall"] = relationship(
        back_populates="schedule",
    )
    time: Mapped[int] = mapped_column(
        Integer,
        nullable=False,
    )
    film_id: Mapped[int] = mapped_column(
        ForeignKey("films.id", ondelete="CASCADE"),
        nullable=False,
    )
    film: Mapped["Film"] = relationship(
        back_populates="schedule",
    )
    day_id: Mapped[int] = mapped_column(
        Integer,
        nullable=False,
    )
    year: Mapped[int] = mapped_column(
        Integer,
        nullable=False,
    )
    orders: Mapped[list["Order"]] = relationship(
        back_populates="schedule",
    )
