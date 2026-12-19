import datetime as dt  # noqa: CPY001
import enum
from typing import TYPE_CHECKING

from backend.src.core import date_utils
from backend.src.core.base.models import OrmModel
from sqlalchemy import DateTime, Enum, ForeignKey, String
from sqlalchemy.orm import Mapped, mapped_column, relationship

if TYPE_CHECKING:
    from backend.src.modules.orders.models import Order


class PaymentStatuses(enum.StrEnum):
    PENDING = "pending"
    SUCCEEDED = "succeeded"
    FAILED = "failed"
    REFUNDED = "refunded"


class PaymentMethods(enum.Enum):
    CARD = "card"
    CASH = "cash"
    BONUSES = "bonuses"


class Payment(OrmModel):
    """Модель платежа."""

    __tablename__ = "payments"

    id: Mapped[int] = mapped_column(
        primary_key=True,
        autoincrement=True,
        nullable=False,
    )
    amount: Mapped[int] = mapped_column(
        nullable=False,
    )
    status: Mapped[PaymentStatuses] = mapped_column(
        Enum(PaymentStatuses),
        default=PaymentStatuses.PENDING,
        nullable=False,
    )
    payment_method: Mapped[str] = mapped_column(
        Enum(PaymentMethods),
        nullable=False,
    )
    gateway_id: Mapped[str] = mapped_column(
        String(255),
        nullable=True,
    )
    created_at: Mapped[dt.datetime] = mapped_column(
        DateTime(timezone=True),
        default=date_utils.get_now,
        nullable=False,
    )
    order_id: Mapped[int] = mapped_column(
        ForeignKey("orders.id", ondelete="CASCADE"),
        nullable=False,
    )
    order: Mapped["Order"] = relationship(
        back_populates="payments",
    )
