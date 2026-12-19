# noqa: CPY001
import datetime as dt

import sqlalchemy
from backend.src.core import date_utils
from backend.src.core.base.services import BaseService
from backend.src.modules.films.models import Film
from backend.src.modules.halls.models import Hall
from backend.src.modules.offices.models import Office
from backend.src.modules.schedule import exceptions
from backend.src.modules.schedule.models import Schedule
from backend.src.modules.schedule.repository import ScheduleRepository
from sqlalchemy.orm import selectinload


class ScheduleService(BaseService[ScheduleRepository]):
    repository_class = ScheduleRepository

    async def get_by_id(self, schedule_id: int) -> Schedule:
        schedule = await self.repository.fetch_one_or_none(Schedule.id == schedule_id)
        if not schedule:
            raise exceptions.SCHEDULE_NOT_FOUND

        return schedule

    async def get_active_schedule_by_id(self, schedule_id: int) -> Schedule:
        """Получить активное расписание по его ID."""  # noqa: RUF002
        current_date = date_utils.get_now()
        day_id = date_utils.day_of_year(current_date)
        year = current_date.year
        time = date_utils.seconds_since_start_of_day(current_date)

        schedule = await self.repository.fetch_one_or_none(
            sqlalchemy.or_(
                sqlalchemy.and_(
                    Schedule.day_id >= day_id,
                    Schedule.year >= year,
                ),
                sqlalchemy.and_(
                    Schedule.day_id == day_id,
                    Schedule.year == year,
                    Schedule.time >= time,
                ),
            ),
            Schedule.hall.has(Hall.active.is_(True)),
            Schedule.id == schedule_id,
            options=(
                selectinload(Schedule.film).options(
                    selectinload(Film.genres),
                ),
                selectinload(Schedule.hall).options(
                    selectinload(Hall.office).selectinload(Office.region),
                ),
            ),
        )

        if not schedule:
            raise exceptions.SCHEDULE_NOT_FOUND

        return schedule

    async def get_active_schedule_for_film(
        self,
        film_id: int,
        region_id: int,
        date_from: dt.datetime | None = None,
        date_to: dt.datetime | None = None,
    ) -> list[Schedule]:
        current_date = date_utils.get_now()
        day_id = date_utils.day_of_year(current_date)
        year = current_date.year
        time = date_utils.seconds_since_start_of_day(current_date)

        conditions = [
            sqlalchemy.or_(
                sqlalchemy.and_(Schedule.day_id > day_id, Schedule.year >= year),
                sqlalchemy.and_(
                    Schedule.day_id == day_id,
                    Schedule.year == year,
                    Schedule.time >= time,
                ),
            ),
            Schedule.hall.has(
                sqlalchemy.and_(
                    Hall.active.is_(True),
                    Hall.office.has(Office.region_id == region_id),
                ),
            ),
            Schedule.film_id == film_id,
        ]

        if date_from:
            time = date_utils.seconds_since_start_of_day(date_from)
            day_id = date_utils.day_of_year(date_from)
            year = date_from.year

            conditions.append(
                sqlalchemy.or_(
                    sqlalchemy.and_(
                        Schedule.day_id > day_id,
                        Schedule.year >= year,
                    ),
                    sqlalchemy.and_(
                        Schedule.day_id == day_id,
                        Schedule.year == year,
                        Schedule.time >= time,
                    ),
                ),
            )

        if date_to:
            time = date_utils.seconds_since_start_of_day(date_to)
            day_id = date_utils.day_of_year(date_to)
            year = date_to.year

            conditions.append(
                Schedule.day_id <= day_id,
                Schedule.year == year,
                Schedule.time <= time,
            )

        return await self.repository.fetch_all(
            *conditions,
            options=(
                selectinload(Schedule.hall)
                .selectinload(Hall.office)
                .selectinload(Office.region),
                selectinload(Schedule.film).selectinload(Film.genres),
            ),
        )
