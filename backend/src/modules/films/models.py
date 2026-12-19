import enum  # noqa: CPY001
from datetime import datetime as dt
from typing import TYPE_CHECKING

from backend.src.core.base.models import OrmModel
from sqlalchemy import (
    Column,
    DateTime,
    Enum,
    ForeignKey,
    Integer,
    Numeric,
    String,
    Table,
    Text,
)
from sqlalchemy.orm import Mapped, mapped_column, relationship

if TYPE_CHECKING:
    from backend.src.modules.actors.models import Actor
    from backend.src.modules.announcements.models import Announcement
    from backend.src.modules.schedule.models import Schedule


class MimeType(enum.Enum):
    VIDEO = "video"
    PHOTO = "photo"

class AgeRestriction(enum.IntEnum):
    ZERO_PLUS = 0
    SIX_PLUS = 6
    TWELVE_PLUS = 12
    SIXTEEN_PLUS = 16
    EIGHTEEN_PLUS = 18

film_genres_association = Table(
    "film_genres",
    OrmModel.metadata,
    Column("film_id", ForeignKey("films.id"), primary_key=True),
    Column("genre_id", ForeignKey("genres.id"), primary_key=True),
)

class Genre(OrmModel):
    """Модель жанра фильма."""

    __tablename__ = "genres"

    id: Mapped[int] = mapped_column(
        Integer,
        primary_key=True,
        autoincrement=True,
        nullable=False,
    )

    title: Mapped[str] = mapped_column(
        String(30),
        nullable=False,
        unique=True,
    )

    films: Mapped[list["Film"]] = relationship(
        "Film",
        secondary=film_genres_association,
        back_populates="genres",
    )

class Film(OrmModel):
    """Модель фильма."""

    __tablename__ = "films"

    id: Mapped[int] = mapped_column(
        Integer(),
        primary_key=True,
        autoincrement=True,
        nullable=False,
    )
    title: Mapped[str] = mapped_column(
        String(100),
        nullable=False,
    )
    description: Mapped[str] = mapped_column(
        Text(),
        nullable=False,
    )
    genres: Mapped[list["Genre"]] = relationship(
        "Genre",
        secondary=film_genres_association,
        back_populates="films",
    )
    rating: Mapped[float] = mapped_column(
        Numeric(4, 2),
        nullable=False,
    )
    director: Mapped[str] = mapped_column(
        String(120),
        nullable=False,
    )
    age_restriction: Mapped[AgeRestriction] = mapped_column(
        Enum(AgeRestriction),
        nullable=False,
    )
    duration_seconds: Mapped[int] = mapped_column(
        Integer(),
        nullable=False,
    )
    cover_url: Mapped[str] = mapped_column(
        String(255),
        nullable=False,
    )
    price: Mapped[int] = mapped_column(
        Integer(),
        nullable=False,
    )
    active_date_from: Mapped[dt.datetime] = mapped_column(
        DateTime(timezone=True),
        nullable=False,
    )
    active_date_to: Mapped[dt.datetime] = mapped_column(
        DateTime(timezone=True),
        nullable=False,
    )
    film_actors: Mapped[list["FilmActor"]] = relationship(
        "FilmActor",
        back_populates="film",
    )
    attachments: Mapped[list["FilmAttachment"]] = relationship(
        "FilmAttachment",
        back_populates="film",
    )
    announcements: Mapped[list["Announcement"]] = relationship(
        "Announcement",
        back_populates="film",
    )
    schedule: Mapped[list["Schedule"]] = relationship(
        "Schedule",
        back_populates="film",
    )


class FilmActor(OrmModel):
    """Связующая модель для связи актеров и фильмов."""

    __tablename__ = "film_actors"

    id: Mapped[int] = mapped_column(
        Integer(),
        primary_key=True,
        autoincrement=True,
        nullable=False,
    )
    actor_id: Mapped[int] = mapped_column(
        ForeignKey("actors.id", ondelete="CASCADE"),
        nullable=False,
    )
    actor: Mapped["Actor"] = relationship(
        back_populates="roles",
    )
    film_id: Mapped[int] = mapped_column(
        ForeignKey("films.id", ondelete="CASCADE"),
        nullable=False,
    )
    film: Mapped["Film"] = relationship(
        back_populates="film_actors",
    )
    role: Mapped[str] = mapped_column(
        String(50),
        nullable=False,
    )

class FilmAttachment(OrmModel):
    """Модель прикрепленного файла к фильму."""

    __tablename__ = "film_attachments"

    id: Mapped[int] = mapped_column(
        Integer(),
        primary_key=True,
        autoincrement=True,
        nullable=False,
    )
    mime_type: Mapped[MimeType] = mapped_column(
        Enum(MimeType),
        nullable=False,
    )
    attachment_url: Mapped[str] = mapped_column(
        String(255),
        nullable=False,
    )
    film_id: Mapped[int] = mapped_column(
        ForeignKey("films.id", ondelete="CASCADE"),
        nullable=False,
    )
    film: Mapped["Film"] = relationship(
        back_populates="attachments",
    )
