# noqa: CPY001
import sqlalchemy
from backend.src.core import date_utils
from backend.src.core.base.services import BaseService
from backend.src.modules.halls.models import Hall
from backend.src.modules.halls.repository import HallsRepository
from backend.src.modules.schedule.models import Schedule
from sqlalchemy.orm import selectinload


class HallsService(BaseService[HallsRepository]):
    repository_class = HallsRepository

    async def get_halls_of_office(self, office_id: int) -> list[Hall]:
        return await self.repository.fetch_all(
            Hall.office_id == office_id,
            Hall.active.is_(True),
            options=(selectinload(Hall.office),),
        )

    async def get_halls_for_film(
        self,
        office_id: int,
        film_id: int,
    ) -> list[Hall]:
        now = date_utils.get_now()
        day_id = date_utils.day_of_year(now)
        time = date_utils.seconds_since_start_of_day(now)

        return await self.repository.fetch_all(
            Hall.active.is_(True),
            Hall.schedule.any(
                sqlalchemy.and_(
                    Schedule.film_id == film_id,
                    Schedule.day_id >= day_id,
                    Schedule.year >= now.year,
                    Schedule.time > time,
                ),
            ),
            Hall.office_id == office_id,
            options=(),
        )
