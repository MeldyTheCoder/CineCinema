from typing import Annotated  # noqa: CPY001

import fastapi
from backend.src.core.dependencies import SessionDep
from backend.src.modules.schedule.service import ScheduleService


async def get_schedule_service(
    session: SessionDep,
) -> ScheduleService:
    return ScheduleService(session)


ScheduleServiceDep = Annotated[ScheduleService, fastapi.Depends(get_schedule_service)]
