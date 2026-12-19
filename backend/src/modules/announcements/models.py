import datetime as dt  # noqa: CPY001
from typing import TYPE_CHECKING

from backend.src.core import date_utils
from backend.src.core.base.models import OrmModel
from sqlalchemy import DateTime, ForeignKey, String, Text
from sqlalchemy.orm import Mapped, mapped_column, relationship

if TYPE_CHECKING:
    from backend.src.modules.films.models import Film


class Announcement(OrmModel):
    """Модель анонсов."""

    __tablename__ = "announcements"

    id: Mapped[int] = mapped_column(
        primary_key=True,
        autoincrement=True,
        nullable=False,
    )
    title: Mapped[str] = mapped_column(
        String(50),
        nullable=False,
    )
    text: Mapped[str] = mapped_column(
        String(100),
        nullable=False,
    )
    cover_url: Mapped[str] = mapped_column(
        Text,
        nullable=False,
    )
    film_id: Mapped[int] = mapped_column(
        ForeignKey("films.id", ondelete="CASCADE"),
        nullable=False,
    )
    film: Mapped["Film"] = relationship(
        back_populates="announcements",
    )
    date_closes: Mapped[dt.datetime] = mapped_column(
        DateTime(timezone=True),
        nullable=True,
    )
    date_created: Mapped[dt.datetime] = mapped_column(
        DateTime(timezone=True),
        nullable=False,
        default=date_utils.get_now,
    )
