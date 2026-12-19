# noqa: CPY001
from backend.src.core.base.repositories import BaseRepository
from backend.src.modules.halls.models import Hall


class HallsRepository(BaseRepository):
    model = Hall
