import datetime as dt  # noqa: CPY001
import enum
from typing import TYPE_CHECKING

from backend.src.core import date_utils
from backend.src.core.base.models import OrmModel
from sqlalchemy import DateTime, Enum, ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship

if TYPE_CHECKING:
    from backend.src.modules.orders.repository import Order
    from backend.src.modules.users.repository import User


class BonusLogType(enum.Enum):
    DEPOSIT = "deposit"
    WITHDRAWAL = "withdrawal"


class BonusLogs(OrmModel):
    """Модель логов бонусов."""

    __tablename__ = "bonus_logs"

    id: Mapped[int] = mapped_column(
        primary_key=True,
        autoincrement=True,
        nullable=False,
    )
    order_id: Mapped[int] = mapped_column(
        ForeignKey("orders.id", ondelete="CASCADE"),
        nullable=False,
    )
    order: Mapped["Order"] = relationship(
        back_populates="bonus_logs",
    )
    bonuses: Mapped[int] = mapped_column(
        nullable=False,
    )
    type: Mapped[BonusLogType] = mapped_column(
        Enum(BonusLogType),
        default=BonusLogType.DEPOSIT,
        nullable=False,
    )
    user_id: Mapped[int] = mapped_column(
        ForeignKey("users.id", ondelete="CASCADE"),
        nullable=False,
    )
    user: Mapped["User"] = relationship(
        back_populates="bonus_logs",
    )
    date_created: Mapped[dt.datetime] = mapped_column(
        DateTime(timezone=True),
        default=date_utils.get_now,
        nullable=False,
    )
