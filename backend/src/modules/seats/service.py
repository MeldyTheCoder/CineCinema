# noqa: CPY001
import sqlalchemy
from backend.src.core import date_utils
from backend.src.core.base.services import BaseService
from backend.src.modules.halls.models import Hall
from backend.src.modules.orders.models import (
    Order,
    OrderStatuses,
    order_seat_association,
)
from backend.src.modules.schedule.models import Schedule
from backend.src.modules.seats.models import Seat
from backend.src.modules.seats.repository import SeatsRepository
from sqlalchemy.orm import joinedload


class SeatsService(BaseService[SeatsRepository]):
    repository_class = SeatsRepository

    async def get_available_seats_for_schedule(
        self,
        schedule_id: int,
        seats_ids: list[int],
    ) -> Seat:
        """Проверка доступности места."""
        return await self.repository.fetch_all(
            Seat.id.in_(seats_ids),
            Seat.orders.any(
                Order.schedule.has(Schedule.id == schedule_id),
                Order.status.in_(
                    [
                        OrderStatuses.NOT_PAID,
                        OrderStatuses.PAID,
                        OrderStatuses.POSTPONED,
                    ],
                ),
            ),
            options=(joinedload(Order.schedule),),
        )

    async def get_all_seats_for_schedule(
        self,
        schedule_id: int,
    ) -> list[tuple[Seat, bool, str]]:
        current_date = date_utils.get_now()
        day_id = date_utils.day_of_year(current_date)
        year = current_date.year
        time = date_utils.seconds_since_start_of_day(current_date)

        unavailable_statuses = [
            OrderStatuses.NOT_PAID,
            OrderStatuses.PAID,
            OrderStatuses.COMPLETE,
            OrderStatuses.POSTPONED,
        ]

        return await self.repository.fetch_all_annotated(
            Schedule.id == schedule_id,
            sqlalchemy.or_(
                sqlalchemy.and_(
                    Schedule.day_id > day_id,
                    Schedule.year == year,
                ),
                sqlalchemy.and_(
                    Schedule.day_id == day_id,
                    Schedule.year == year,
                    Schedule.time > time,
                ),
            ),
            Schedule.hall.has(Hall.active.is_(True)),
            annotations=[
                self.repository.is_available_annotation(
                    schedule_id=schedule_id, unavailable_statuses=unavailable_statuses,
                ),
                self.repository.verbose_name_annotation(),
            ],
            options=(
                joinedload(order_seat_association),
                joinedload(Order.schedule).joinedload(Schedule.hall),
            ),
        )

    async def get_order_seats(
        self,
        order_id: int,
    ) -> list[Seat]:
        return await self.repository.fetch_all(
            order_seat_association.c.order_id == order_id,
            options=(joinedload(order_seat_association),),
        )

    async def get_hall_seats(
        self,
        hall_id: int,
    ) -> list[Seat]:
        return await self.repository.fetch_all(
            Seat.hall.id == hall_id,
            options=(joinedload(Seat.hall),),
        )
