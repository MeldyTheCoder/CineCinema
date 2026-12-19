# noqa: CPY001
import pydantic
from backend.src.core.base.dto import BaseDto


class HallsForFilmRequestDto(BaseDto):
    """Модель валидации формы запроса списка залов для фильма."""

    office_id: int = pydantic.Field(alias="officeId", title="ID офиса")


class HallResponseDto(BaseDto):
    """Модель валидации сущности зала для вывода пользователю."""

    id: int = pydantic.Field(alias="id", title="ID зала")
    title: str = pydantic.Field(alias="title", title="Название зала")
    price_factor: float = pydantic.Field(
        alias="priceFactor",
        title="Коэффициент стоимости на билет",
        default=1.0,
    )
    columns: int = pydantic.Field(
        alias="columns", ge=1, default=1, title="Колонки мест в зале",
    )
    rows: int = pydantic.Field(
        alias="rows", ge=1, default=1, title="Рядов мест в зале",
    )
    active: bool = pydantic.Field(
        alias="active", title="Флаг активности зала",
    )
    office_id: int = pydantic.Field(alias="id", title="ID филиала")

class HallsListResponseDto(pydantic.RootModel[list[HallResponseDto]]):
    """Модель валидации списка сущностей зала."""

    root: list[HallResponseDto]
