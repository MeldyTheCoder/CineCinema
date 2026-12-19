from typing import Annotated  # noqa: CPY001

import fastapi
from backend.src.core.dependencies import SessionDep
from backend.src.modules.films.attachments.service import FilmAttachmentsService
from backend.src.modules.films.film_actors.service import FilmActorsService
from backend.src.modules.films.service import FilmsService


async def get_films_service(
    session: SessionDep,
) -> FilmsService:
    return FilmsService(session)


async def get_film_actors_service(
    session: SessionDep,
) -> FilmActorsService:
    return FilmActorsService(session)

async def get_film_attachments_service(
    session: SessionDep,
) -> FilmAttachmentsService:
    return FilmAttachmentsService(session)


FilmActorsServiceDep = Annotated[
    FilmActorsService, fastapi.Depends(get_film_actors_service),
]

FilmsServiceDep = Annotated[
    FilmsService, fastapi.Depends(get_films_service),
]

FilmAttachmentsServiceDep = Annotated[
    FilmAttachmentsService, fastapi.Depends(get_film_attachments_service),
]
