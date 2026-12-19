# noqa: CPY001
import fastapi
from backend.src.modules.actors.dependencies import ActorsServiceDep
from backend.src.modules.actors.dto import ActorsListResponseDto
from backend.src.modules.films.dependencies import (
    FilmActorsServiceDep,
)
from backend.src.modules.films.dto import FilmActorsListResponseDto

router = fastapi.APIRouter(
    prefix="/actors",
    tags=["Актеры"],
)


@router.get("/", name="Вывод всех актеров")
async def get_actors(service: ActorsServiceDep) -> ActorsListResponseDto:
    return await service.get_actors()


@router.get("/for-film/{film_id}/", name="Вывод актеров фильма")
async def get_actors_for_film(
    film_id: int,
    service: FilmActorsServiceDep,
) -> FilmActorsListResponseDto:
    return await service.get_film_actors(film_id=film_id)
