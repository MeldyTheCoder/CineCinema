# noqa: CPY001
from backend.src.core.base.repositories import BaseRepository
from backend.src.modules.announcements.models import Announcement


class AnnouncementsRepository(BaseRepository[Announcement]):
    model_class = Announcement
