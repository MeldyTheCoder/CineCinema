# noqa: CPY001
from backend.src.core.base.services import BaseService
from backend.src.modules.offices.models import Office
from backend.src.modules.offices.repository import OfficesRepository
from sqlalchemy.orm import joinedload


class OfficesService(BaseService[OfficesRepository]):
    repository_class = OfficesRepository

    async def get_offices_by_region(self, region_id: int) -> list[Office]:
        return await self.repository.fetch_all(
            Office.region_id == region_id, options=(joinedload(Office.region),),
        )
