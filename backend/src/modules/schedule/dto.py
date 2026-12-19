# noqa: CPY001
import datetime as dt

import pydantic
from backend.src.core.base.dto import BaseDto
from backend.src.modules.films.dto import FilmResponseDto
from backend.src.modules.halls.dto import HallResponseDto


class ScheduleResponseDto(BaseDto):
    """Модель вывода расписания во внешний API."""

    id: int = pydantic.Field(alias="id", title="ID расписания")
    hall: HallResponseDto = pydantic.Field(
        alias="hall",
        title="Зал, привязанный к заказу",
    )
    film: FilmResponseDto = pydantic.Field(
        alias="film",
        title="Фильм, к которому привязано расписание",
    )
    time: int = pydantic.Field(
        alias="time", title="Время суток начала фильма (в секундах)", ge=1, le=86_400,
    )
    day_id: int = pydantic.Field(
        alias="dayId", title="Порядковый номер дня в году", ge=1, le=365,
    )
    year: int = pydantic.Field(
        alias="year", title="Год", ge=2020,
    )

class ScheduleListResponseDto(pydantic.RootModel[list[ScheduleResponseDto]]):
    root: list[ScheduleResponseDto]

class ScheduleRequestDto(BaseDto):
    """Модель валидации формы запроса на расписание фильмов."""

    film_id: int = pydantic.Field(
        alias="filmId",
        default=None,
        title="ID фильма",
    )
    date_from: dt.datetime | None = pydantic.Field(
        alias="dateFrom",
        default=None,
        title="Минимальная дата расписания",
    )
    date_to: dt.datetime | None = pydantic.Field(
        alias="dateTo",
        default=None,
        title="Максимальная дата расписания",
    )
    region_id: int = pydantic.Field(
        alias="regionId",
        title="ID региона",
    )
