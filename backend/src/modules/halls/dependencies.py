from typing import Annotated  # noqa: CPY001

import fastapi
from backend.src.core.dependencies import SessionDep
from backend.src.modules.halls.service import HallsService


async def get_halls_service(
    session: SessionDep,
) -> HallsService:
    return HallsService(session)


HallsServiceDep = Annotated[HallsService, fastapi.Depends(get_halls_service)]
