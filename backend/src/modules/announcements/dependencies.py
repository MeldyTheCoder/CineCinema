# noqa: CPY001
from typing import Annotated

import fastapi
from backend.src.core.dependencies import SessionDep
from backend.src.modules.announcements.service import AnnouncementsService


async def get_announcements_service(
    session: SessionDep,
) -> AnnouncementsService:
    return AnnouncementsService(session)


AnnouncementsServiceDep = Annotated[
    AnnouncementsService, fastapi.Depends(get_announcements_service),
]
