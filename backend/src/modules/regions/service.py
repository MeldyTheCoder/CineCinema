# noqa: CPY001
from backend.src.core.base.services import BaseService
from backend.src.modules.regions.models import Region
from backend.src.modules.regions.repository import RegionsRepository


class RegionsService(BaseService[RegionsRepository]):
    repository_class = RegionsRepository

    async def get_regions(self) -> list[Region]:
        """Вывод списка доступных регионов."""
        return await self.repository.fetch_all()
