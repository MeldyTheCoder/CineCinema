# noqa: CPY001
from backend.src.core.base.repositories import BaseRepository
from backend.src.modules.orders.models import (
    Order,
    OrderStatuses,
    order_seat_association,
)
from backend.src.modules.seats.models import Seat
from sqlalchemy import ColumnElement, exists, func, select


class SeatsRepository(BaseRepository):
    model = Seat

    @staticmethod
    def verbose_name_annotation() -> ColumnElement[str]:
        seat_number = func.row_number().over(
            partition_by=(Seat.hall_id, Seat.row),
            order_by=Seat.column,
        )

        return func.concat(
            Seat.row,
            " ряд ",
            seat_number,
            " место",
        ).label("verbose_name")

    @staticmethod
    def is_available_annotation(
        schedule_id: int, unavailable_statuses: list[OrderStatuses],
    ) -> ColumnElement[bool]:
        return (
            ~exists(
                select(1)
                .select_from(
                    order_seat_association.join(
                        Order,
                        order_seat_association.c.order_id == Order.id,
                    ),
                )
                .where(
                    order_seat_association.c.seat_id == Seat.id,
                    Order.schedule_id == schedule_id,
                    Order.status.in_(unavailable_statuses),
                ),
            )
        ).label("is_available")
