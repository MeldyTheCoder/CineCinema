# noqa: CPY001
from backend.src.core import date_utils
from backend.src.core.base.services import BaseService
from backend.src.modules.announcements.dto import AnnouncementsListResponseDto
from backend.src.modules.announcements.models import Announcement
from backend.src.modules.announcements.repository import AnnouncementsRepository


class AnnouncementsService(BaseService[AnnouncementsRepository]):
    repository_class = AnnouncementsRepository

    async def get_active_announcements(self) -> AnnouncementsListResponseDto:
        current_date = date_utils.get_now()
        return await self.repository.fetch_all(
            Announcement.date_closes >= current_date,
        )
