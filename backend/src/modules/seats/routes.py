# noqa: CPY001
from typing import Annotated

import fastapi
from backend.src.modules.seats.dependencies import SeatsServiceDep
from backend.src.modules.seats.dto import (
    ScheduleSeatsListResponseDto,
    SeatsListResponseDto,
    SeatsStatusRequestDto,
)

router = fastapi.APIRouter(
    prefix="/seats",
    tags=["Места в зале"],
)


@router.post(
    "/for-schedule/{schedule_id}/available",
    name="Проверка статуса выбранных мест",
)
async def get_available_seats_for_schedule(
    schedule_id: int,
    data: Annotated[SeatsStatusRequestDto, fastapi.Query()],
    service: SeatsServiceDep,
) -> SeatsListResponseDto:
    """Вывод списка доступных мест под указанную ячейку расписания.
    Иными словами - выводит список еще свободных мест в зале для заказа.
    """  # noqa: D205
    return await service.get_available_seats_for_schedule(
        schedule_id=schedule_id,
        seats_ids=data.seats,
    )

@router.get(
    "/for-schedule/{schedule_id}/",
    name="Вывод списка мест для указанного расписания",
)
async def get_all_seats_for_schedule(
    schedule_id: int,
    service: SeatsServiceDep,
) -> ScheduleSeatsListResponseDto:
    data = await service.get_all_seats_for_schedule(schedule_id=schedule_id)
    return ScheduleSeatsListResponseDto.from_annotated(data)
