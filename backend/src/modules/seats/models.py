import enum  # noqa: CPY001
from typing import TYPE_CHECKING

from backend.src.core.base.models import OrmModel
from backend.src.modules.orders.models import order_seat_association
from sqlalchemy import Enum, ForeignKey, Integer, Numeric
from sqlalchemy.orm import Mapped, mapped_column, relationship

if TYPE_CHECKING:
    from backend.src.modules.halls.models import Hall
    from backend.src.modules.orders.models import Order


class SeatType(enum.Enum):
    STANDART = "standart"
    VIP = "vip"
    DISABLED = "disabled"
    VOID = "void"


class Seat(OrmModel):
    """Модель места в зале."""

    __tablename__ = "seats"

    id: Mapped[int] = mapped_column(
        primary_key=True,
        autoincrement=True,
        nullable=False,
    )
    row: Mapped[int] = mapped_column(
        Integer,
        nullable=False,
    )
    column: Mapped[int] = mapped_column(
        Integer,
        nullable=False,
    )
    hall_id: Mapped[int] = mapped_column(
        ForeignKey("halls.id", ondelete="CASCADE"),
        nullable=False,
    )
    hall: Mapped["Hall"] = relationship(
        back_populates="seats",
    )
    price_factor: Mapped[float] = mapped_column(
        Numeric(precision=3, scale=2),
        nullable=False,
        default=1.0,
    )
    type: Mapped[SeatType] = mapped_column(
        Enum(SeatType),
        nullable=False,
        default=SeatType.STANDART,
    )
    orders: Mapped[list["Order"]] = relationship(
        secondary=order_seat_association,
        back_populates="seats",
    )
