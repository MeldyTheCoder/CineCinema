# noqa: CPY001
from typing import TYPE_CHECKING

from backend.src.core.base.models import OrmModel
from sqlalchemy import String, Text
from sqlalchemy.orm import Mapped, mapped_column, relationship

if TYPE_CHECKING:
    from backend.src.modules.films.models import FilmActor


class Actor(OrmModel):
    """Модель актера."""

    __tablename__ = "actors"

    id: Mapped[int] = mapped_column(
        primary_key=True,
        autoincrement=True,
        nullable=False,
    )

    first_name: Mapped[str] = mapped_column(
        String(50),
        nullable=False,
    )

    last_name: Mapped[str] = mapped_column(
        String(50),
        nullable=False,
    )

    photo_url: Mapped[str] = mapped_column(
        Text,
        nullable=False,
    )
    roles: Mapped[list["FilmActor"]] = relationship(
        back_populates="actor",
    )

