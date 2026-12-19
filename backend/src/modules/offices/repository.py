# noqa: CPY001
from backend.src.core.base.repositories import BaseRepository
from backend.src.modules.offices.models import Office


class OfficesRepository(BaseRepository):
    model = Office
