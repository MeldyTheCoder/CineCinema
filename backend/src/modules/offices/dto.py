# noqa: CPY001
import pydantic
from backend.src.core.base.dto import BaseDto
from backend.src.modules.regions.dto import RegionResponseDto


class OfficeResponseDto(BaseDto):
    id: int = pydantic.Field(
        alias="id",
        title="ID филиала",
    )
    title: str = pydantic.Field(
        alias="title",
        title="Название",
        max_length=100,
    )
    address: str = pydantic.Field(
        alias="address",
        title="Адрес",
        max_length=100,
    )
    region: RegionResponseDto = pydantic.Field(
        alias="region",
        title="Регион",
    )
    longitude: float = pydantic.Field(
        alias="longitude",
        title="Долгота",
    )
    latitude: float = pydantic.Field(
        alias="latitude",
        title="Широта",
    )
    active: bool = pydantic.Field(
        alias="active",
        title="Флаг активности",
    )

class OfficesListResponseDto(pydantic.RootModel[list[OfficeResponseDto]]):
    root: list[OfficeResponseDto]

class OfficesRequestDto(BaseDto):
    """Модель валидации формы запроса на все доступные офисы."""

    region_id: int | None = pydantic.Field(
        alias="regionId", default=None, title="ID региона",
    )
