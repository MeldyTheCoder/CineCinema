# noqa: CPY001
from backend.src.core.base.repositories import BaseRepository
from backend.src.modules.regions.models import Region


class RegionsRepository(BaseRepository):
    model = Region
