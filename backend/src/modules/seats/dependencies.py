from typing import Annotated  # noqa: CPY001

import fastapi
from backend.src.core.dependencies import SessionDep
from backend.src.modules.seats.service import SeatsService


async def get_schedule_service(
    session: SessionDep,
) -> SeatsService:
    return SeatsService(session)


SeatsServiceDep = Annotated[SeatsService, fastapi.Depends(get_schedule_service)]
