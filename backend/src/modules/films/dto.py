# noqa: CPY001
import datetime as dt

import pydantic
from backend.src.core.base.dto import BaseDto
from backend.src.modules.actors.dto import ActorResponseDto
from backend.src.modules.films.models import AgeRestriction, MimeType


class GenreResponseDto(BaseDto):
    """Модель жанра фильма."""

    id: int = pydantic.Field(
        alias="id",
        title="ID жанра",
    )

    title: str = pydantic.Field(
        alias="title",
        title="Название",
        max_length=30,
    )


class GenresListResponseDto(pydantic.RootModel[list[GenreResponseDto]]):
    root: list[GenreResponseDto]


class FilmResponseDto(BaseDto):
    """Модель фильма."""

    id: int = pydantic.Field(
        alias="id",
        title="ID фильма",
    )
    title: str = pydantic.Field(
        alias="title",
        title="Заголовок фильма",
        max_length=100,
    )
    description: str = pydantic.Field(
        alias="description",
        title="Описание фильма",
    )
    genres: GenresListResponseDto = pydantic.Field(
        alias="genres",
        title="Жанры фильма",
    )
    rating: float = pydantic.Field(
        alias="rating",
        title="Рейтинг IMDB",
        ge=0,
        le=10,
    )
    director: str = pydantic.Field(
        alias="director",
        title="Режиссер",
        max_length=120,
    )
    age_restriction: AgeRestriction = pydantic.Field(
        alias="ageRestriction",
        title="Возрастное ограничение",
    )
    duration_seconds: int = pydantic.Field(
        alias="durationSeconds",
        title="Продолжительность фильма (в секундах)",
    )
    cover_url: str = pydantic.Field(
        alias="coverUrl",
        title="URL изображения обложки фильма",
        max_length=220,
    )
    price: int = pydantic.Field(
        alias="price",
        title="Цена фильма (базовая)",
    )
    active_date_from: dt.datetime = pydantic.Field(
        alias="activeDateFrom",
        title="Дата начала проката фильма",
    )
    active_date_to: dt.datetime = pydantic.Field(
        alias="activeDateTo",
        title="Дата окончания проката фильма",
    )


class FilmsListResponseDto(pydantic.RootModel[list[FilmResponseDto]]):
    root: list[FilmResponseDto]


class FilmActorResponseDto(BaseDto):
    """Связующая модель для связи актеров и фильмов."""

    id: int = pydantic.Field(
        alias="id",
        title="ID записи",
    )
    actor: ActorResponseDto = pydantic.Field(
        alias="actor",
        title="Актер",
    )
    film: FilmResponseDto = pydantic.Field(
        alias="film",
        title="Фильм",
    )
    role: str = pydantic.Field(
        alias="role",
        title="Роль актера в фильме",
        max_length=50,
    )


class FilmActorsListResponseDto(pydantic.RootModel[list[FilmActorResponseDto]]):
    root: list[FilmActorResponseDto]


class FilmAttachmentResponseDto(BaseDto):
    """Модель прикрепленного файла к фильму."""

    __tablename__ = "film_attachments"

    id: int = pydantic.Field(
        alias="id",
        title="ID записи",
    )
    mime_type: MimeType = pydantic.Field(
        alias="mimeType",
        title="Тип вложения",
    )
    attachment_url: str = pydantic.Field(
        alias="attachmentUrl",
        title="URL вложения на сервере",
    )
    film: FilmResponseDto = pydantic.Field(
        alias="film",
        title="Фильм",
    )


class FilmAttachmentsListResponseDto(
    pydantic.RootModel[list[FilmAttachmentResponseDto]],
):
    root: list[FilmAttachmentResponseDto]


class FimlsSearchRequestDto(BaseDto):
    """Модель валидации формы запроса списка фильмов."""

    age_restriction: AgeRestriction | None = pydantic.Field(
        alias="ageRestiction",
        default=None,
    )

    genres_ids: list[int] | None = pydantic.Field(
        alias="genresId",
        default=None,
    )

    rating_from: float | None = pydantic.Field(
        alias="ratingFrom",
        default=None,
    )

    rating_to: float | None = pydantic.Field(
        alias="ratingTo",
        default=None,
    )

    search: str | None = pydantic.Field(
        alias="search",
        default=None,
    )

    office_id: int | None = pydantic.Field(
        alias="officeId",
        default=None,
        title="ID офиса",
    )
