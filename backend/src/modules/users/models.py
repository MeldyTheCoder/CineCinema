from datetime import datetime as dt  # noqa: CPY001
from typing import TYPE_CHECKING

from backend.src.core import settings
from backend.src.core.base.models import OrmModel
from sqlalchemy import DateTime, Integer, String, Text
from sqlalchemy.orm import Mapped, mapped_column, relationship

if TYPE_CHECKING:
    from backend.src.modules.bonus_logs.models import BonusLogs
    from backend.src.modules.orders.models import Order


def get_current_time() -> dt.datetime:
    return dt.datetime.now(tz=settings.TIMEZONE)

class User(OrmModel):
    """Модель пользователя."""

    __tablename__ = "users"

    id: Mapped[int] = mapped_column(
        Integer(),
        primary_key=True,
        autoincrement=True,
    )
    first_name: Mapped[str] = mapped_column(
        String(50),
        nullable=False,
    )
    last_name: Mapped[str | None] = mapped_column(
        String(50),
        nullable=True,
    )
    phone: Mapped[str] = mapped_column(
        String(20),
        nullable=False,
    )
    email: Mapped[str | None] = mapped_column(
        String(120),
        nullable=True,
    )
    avatar: Mapped[str | None] = mapped_column(
        Text,
        nullable=True,
    )
    registration_date: Mapped[dt.datetime | None] = mapped_column(
        DateTime(timezone=True),
        default=get_current_time,
        nullable=True,
    )
    bonus_logs: Mapped[list["BonusLogs"]] = relationship(
        "BonusLogs",
        back_populates="user",
    )
    orders: Mapped[list["Order"]] = relationship(
        "Order",
        back_populates="user",
    )
