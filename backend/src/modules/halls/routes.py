# noqa: CPY001
import fastapi
from backend.src.modules.halls.dependencies import HallsServiceDep
from backend.src.modules.halls.dto import (
    HallsForFilmRequestDto,
    HallsListResponseDto,
)
from backend.src.modules.seats.dependencies import SeatsServiceDep
from backend.src.modules.seats.dto import SeatsListResponseDto

router = fastapi.APIRouter(
    prefix="/halls",
    tags=["Залы"],
)


@router.get(
    "/{office_id}/",
    name="Вывод всех залов офиса",
)
async def get_halls(office_id: int, service: HallsServiceDep) -> HallsListResponseDto:
    return await service.get_halls_of_office(office_id)


@router.get(
    "/for-film/{film_id}/",
    name="Вывод всех ближайших по расписанию залов, в которых идет указанный фильм",
    deprecated=True,
)
async def get_halls_for_film(
    data: HallsForFilmRequestDto,
    film_id: int,
    service: HallsServiceDep,
) -> HallsListResponseDto:
    return await service.get_halls_for_film(office_id=data.office_id, film_id=film_id)


@router.get("/{hall_id}/seats/", name="Вывод доступных мест в зале.", deprecated=True)
async def get_hall_seats(
    hall_id: int, service: SeatsServiceDep,
) -> SeatsListResponseDto:
    return await service.get_hall_seats(hall_id)
