# noqa: CPY001
import typing

import fastapi
from backend.src.modules.schedule.dependencies import ScheduleServiceDep
from backend.src.modules.schedule.dto import (
    ScheduleListResponseDto,
    ScheduleRequestDto,
    ScheduleResponseDto,
)

router = fastapi.APIRouter(
    prefix="/schedule",
    tags=["Расписание"],
)


@router.get(
    "/",
    name="Вывод расписания",
)
async def get_active_schedule_for_film(
    form_data: typing.Annotated[ScheduleRequestDto, fastapi.Query()],
    service: ScheduleServiceDep,
) -> ScheduleListResponseDto:
    """Вывод расписания по региону, фильму, дате начала и дате окончания фильма."""
    return await service.get_active_schedule_for_film(
        film_id=form_data.film_id,
        region_id=form_data.region_id,
        date_from=form_data.date_from,
        date_to=form_data.date_to,
    )


@router.get("/{schedule_id}/", name="Вывод активного расписания по ID")
async def get_schedule_by_id(
    schedule_id: int, service: ScheduleServiceDep,
) -> ScheduleResponseDto:
    return await service.get_active_schedule_by_id(schedule_id=schedule_id)
