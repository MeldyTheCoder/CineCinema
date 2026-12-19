# noqa: CPY001
import datetime as dt

import pydantic
from backend.src.core.base.dto import BaseDto
from backend.src.modules.films.dto import FilmResponseDto


class AnnouncementResponseDto(BaseDto):
    """Модель анонса фильма для вывода во внешнее API."""

    id: int = pydantic.Field(alias="id", title="ID фильма")
    title: str = pydantic.Field(alias="title", title="Заголовок")
    text: str = pydantic.Field(alias="text", title="Текст карточки")
    cover_url: str = pydantic.Field(
        alias="coverUrl",
        title="URL изображения обложки",
    )
    film: FilmResponseDto = pydantic.Field(
        alias="film",
        title="Фильм, привязаннный к анонсу",
    )
    date_closes: dt.datetime | None = pydantic.Field(
        alias="dateCloses",
        title="Дата закрытия анонса",
    )
    date_created: dt.datetime = pydantic.Field(
        alias="dateCreated", title="Дата открытия анонса",
    )

class AnnouncementsListResponseDto(pydantic.RootModel[list[AnnouncementResponseDto]]):
    root: list[AnnouncementResponseDto]
