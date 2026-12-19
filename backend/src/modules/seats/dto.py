# noqa: CPY001
import typing

import pydantic
from backend.src.core.base.dto import BaseDto
from backend.src.modules.halls.dto import HallResponseDto
from backend.src.modules.seats.models import SeatType


class SeatResponseDto(BaseDto):
    id: int = pydantic.Field(
        alias="id",
        title="ID места",
    )
    row: int = pydantic.Field(
        alias="row",
        title="Ряд",
        ge=1,
    )
    column: int = pydantic.Field(
        alias="column",
        title="Место в ряду",
        ge=1,
    )
    hall: HallResponseDto = pydantic.Field(
        alias="row",
        title="Ряд",
        ge=1,
    )
    price_factor: float = pydantic.Field(
        alias="priceFactor",
        title="Коэфициент стоимости",
        default=1,
        gt=0,
    )
    type: SeatType = pydantic.Field(
        alias="type",
        title="Вид места",
        default=SeatType.STANDART,
    )


class SeatsListResponseDto(pydantic.RootModel[list[SeatResponseDto]]):
    root: list[SeatResponseDto]


class SeatsStatusRequestDto(BaseDto):
    seats: list[int] = pydantic.Field(
        alias="seats",
        title="ID мест",
    )


class ScheduleSeatResponseDto(BaseDto):
    seat: SeatResponseDto = pydantic.Field(
        alias="seat",
        title="Место",
    )
    is_available: bool = pydantic.Field(
        alias="isAvailable",
        title="Место доступно",
    )
    verbose_name: str = pydantic.Field(
        alias="verboseName",
        title="Заголовок места",
    )


class ScheduleSeatsListResponseDto(pydantic.RootModel[list[ScheduleSeatResponseDto]]):
    root: list[ScheduleSeatResponseDto]

    @classmethod
    def from_annotated(cls, records: list[tuple[SeatResponseDto, bool]]) -> typing.Self:
        return cls(
            root=[
                ScheduleSeatResponseDto(
                    seat=seat_data, isAvailable=is_available, verboseName=verbose_name,
                )
                for seat_data, is_available, verbose_name in records
            ],
        )
