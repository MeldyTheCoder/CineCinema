# noqa: CPY001

import pydantic
from backend.src.core.base.dto import BaseDto


class RegionResponseDto(BaseDto):
    id: int = pydantic.Field(
        alias="id",
        title="ID региона",
    )
    title: str = pydantic.Field(
        alias="title",
        title="Заголовок",
        max_length=100,
    )
    longitude: float = pydantic.Field(
        alias="longitude",
        title="Долгота",
    )
    latitude: float = pydantic.Field(
        alias="latitude",
        title="Широта",
    )

class RegionsListResponseDto(pydantic.RootModel[list[RegionResponseDto]]):
    root: list[RegionResponseDto]
