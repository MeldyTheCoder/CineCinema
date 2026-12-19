# noqa: CPY001
from typing import Annotated

import fastapi
from backend.src.modules.films.dependencies import (
    FilmAttachmentsServiceDep,
    FilmsServiceDep,
)
from backend.src.modules.films.dto import (
    FilmAttachmentsListResponseDto,
    FilmResponseDto,
    FilmsListResponseDto,
    FimlsSearchRequestDto,
)

router = fastapi.APIRouter(
    prefix="/films",
    tags=["Фильмы"],
)

@router.get(
    "/",
    name="Вывод списка фильмов в прокате",
)
async def get_films(service: FilmsServiceDep) -> FilmsListResponseDto:
    return await service.get_current_films()

@router.get(
    "/search/",
    name="Поиск фильмов в прокате",
)
async def search_films(
    data: Annotated[FimlsSearchRequestDto, fastapi.Query()],
    service: FilmsServiceDep,
) -> FilmsListResponseDto:
    return await service.search_films(
        search_string=data.search,
        age_restriction=data.age_restriction,
        rating_to=data.rating_to,
        rating_from=data.rating_from,
        genres_ids=data.genres_ids,
    )

@router.get("/{film_id}/", name="Вывод фильма по ID")
async def get_film(film_id: int, service: FilmsServiceDep) -> FilmResponseDto:
    return await service.get_by_id(film_id)


@router.get("/{film_id}/attachments/", name="Вывод списка изображений фильма")
async def get_film_attachments(
    film_id: int, service: FilmAttachmentsServiceDep,
) -> FilmAttachmentsListResponseDto:
    return await service.get_film_attachments(film_id)
