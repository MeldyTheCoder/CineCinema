import datetime as dt  # noqa: CPY001
import enum
from typing import TYPE_CHECKING

from backend.src.core import date_utils
from backend.src.core.base.models import OrmModel
from sqlalchemy import Column, DateTime, Enum, ForeignKey, Integer, Table
from sqlalchemy.orm import Mapped, mapped_column, relationship

if TYPE_CHECKING:
    from backend.src.modules.bonus_logs.models import BonusLogs
    from backend.src.modules.offices.models import Office
    from backend.src.modules.payments.models import Payment
    from backend.src.modules.schedule.models import Schedule
    from backend.src.modules.seats.models import Seat
    from backend.src.modules.users.models import User


class OrderStatuses(enum.Enum):
    NOT_PAID = "not_paid"
    PAID = "paid"
    COMPLETE = "complete"
    POSTPONED = "postponed"
    CANCELED = "canceled"
    REFUND = "refund"


# Связующая таблица для связи заказов и мест
order_seat_association = Table(
    "order_seats",
    OrmModel.metadata,
    Column("order_id", ForeignKey("orders.id"), primary_key=True),
    Column("seat_id", ForeignKey("seats.id"), primary_key=True),
)


class Order(OrmModel):
    """Модель заказа."""

    __tablename__ = "orders"

    id: Mapped[int] = mapped_column(
        primary_key=True,
        autoincrement=True,
        nullable=False,
    )
    schedule_id: Mapped[int] = mapped_column(
        ForeignKey("schedule.id"),
        nullable=False,
    )
    schedule: Mapped["Schedule"] = relationship(
        back_populates="orders",
    )
    seats: Mapped[list["Seat"]] = relationship(
        secondary=order_seat_association,
        back_populates="orders",
        lazy="select",
    )
    date_created: Mapped[dt.datetime] = mapped_column(
        DateTime(timezone=True),
        nullable=False,
        default=date_utils.get_now,
    )
    user_id: Mapped[int] = mapped_column(
        ForeignKey("users.id", ondelete="RESTRICT", onupdate="CASCADE"),
        nullable=True,
    )
    user: Mapped["User"] = relationship(
        back_populates="orders",
    )
    office_id: Mapped[int] = mapped_column(
        ForeignKey("offices.id", ondelete="RESTRICT", onupdate="CASCADE"),
        nullable=False,
    )
    office: Mapped["Office"] = relationship(
        back_populates="orders",
    )
    status: Mapped[OrderStatuses] = mapped_column(
        Enum(OrderStatuses),
        default=OrderStatuses.NOT_PAID,
        nullable=False,
    )
    price: Mapped[int] = mapped_column(
        Integer,
        nullable=False,
        default=0,
    )
    bonus_logs: Mapped[list["BonusLogs"]] = relationship(
        "BonusLogs",
        back_populates="order",
    )
    payments: Mapped[list["Payment"]] = relationship(
        "Payment",
        back_populates="order",
    )
