# noqa: CPY001
from backend.src.core.base.repositories import BaseRepository
from backend.src.modules.schedule.models import Schedule


class ScheduleRepository(BaseRepository):
    model = Schedule
