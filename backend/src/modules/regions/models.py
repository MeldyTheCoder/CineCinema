# noqa: CPY001
from typing import TYPE_CHECKING

from backend.src.core.base.models import OrmModel
from sqlalchemy import Numeric, String
from sqlalchemy.orm import Mapped, mapped_column, relationship

if TYPE_CHECKING:
    from backend.src.modules.offices.models import Office


class Region(OrmModel):
    """Модель региона."""

    __tablename__ = "regions"

    id: Mapped[int] = mapped_column(
        primary_key=True,
        autoincrement=True,
    )
    title: Mapped[str] = mapped_column(
        String(100),
        nullable=False,
        unique=True,
    )
    longitude: Mapped[float] = mapped_column(
        Numeric(9, 6),
        nullable=False,
    )
    latitude: Mapped[float] = mapped_column(
        Numeric(9, 6),
        nullable=False,
    )
    offices: Mapped[list["Office"]] = relationship(
        back_populates="region",
    )
