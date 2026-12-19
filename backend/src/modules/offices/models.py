# noqa: CPY001
from typing import TYPE_CHECKING

from backend.src.core.base.models import OrmModel
from sqlalchemy import Boolean, ForeignKey, Numeric, String, UniqueConstraint
from sqlalchemy.orm import Mapped, mapped_column, relationship

if TYPE_CHECKING:
    from backend.src.modules.halls.models import Hall
    from backend.src.modules.orders.models import Order
    from backend.src.modules.regions.repository import Region


class Office(OrmModel):
    """Модель офиса."""

    __tablename__ = "offices"

    __table_args__ = (
        UniqueConstraint(
            "address",
            "region_id",
            name="uq_offices_address_region_id",
        ),
    )

    id: Mapped[int] = mapped_column(
        primary_key=True,
        autoincrement=True,
        nullable=False,
    )
    title: Mapped[str] = mapped_column(
        String(100),
        nullable=False,
    )
    address: Mapped[str] = mapped_column(
        String(100),
        nullable=False,
    )
    region_id: Mapped[int] = mapped_column(
        ForeignKey("regions.id"),
        nullable=False,
    )
    region: Mapped["Region"] = relationship(
        back_populates="offices",
    )
    longitude: Mapped[float] = mapped_column(
        Numeric(precision=9, scale=6),
        nullable=False,
    )
    latitude: Mapped[float] = mapped_column(
        Numeric(precision=9, scale=6),
        nullable=False,
    )
    active: Mapped[bool] = mapped_column(
        Boolean,
        default=True,
        nullable=False,
    )
    orders: Mapped[list["Order"]] = relationship(
        "Order",
        back_populates="office",
    )
    halls: Mapped[list["Hall"]] = relationship(
        "Hall",
        back_populates="office",
    )
