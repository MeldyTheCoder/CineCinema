from typing import Annotated  # noqa: CPY001

import fastapi
from backend.src.core.dependencies import SessionDep
from backend.src.modules.actors.service import ActorsService


async def get_actors_service(
    session: SessionDep,
) -> ActorsService:
    return ActorsService(session)


ActorsServiceDep = Annotated[ActorsService, fastapi.Depends(get_actors_service)]
