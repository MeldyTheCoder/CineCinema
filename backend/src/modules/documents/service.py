# noqa: CPY001
from typing import TYPE_CHECKING

from backend.src.core import date_utils
from backend.src.core.base.services import BaseService
from backend.src.modules.documents import exceptions
from backend.src.modules.documents.core import ReceiptDocument, TicketDocument
from backend.src.modules.orders import exceptions as orders_exceptions
from backend.src.modules.orders.models import OrderStatuses
from backend.src.modules.orders.service import OrdersService
from backend.src.modules.payments.service import PaymentsService
from backend.src.modules.seats.service import SeatsService
from sqlalchemy.ext.asyncio import AsyncSession

if TYPE_CHECKING:
    from backend.src.modules.documents.types import (
        ReceiptTemplateData,
        TicketSeatTemplateData,
        TicketTemplateData,
    )


class DocumentsService(BaseService[None]):
    repository_class = None

    def __init__(self, session: AsyncSession) -> None:
        """Initialize the documents service for the given database session."""
        super().__init__(session)
        self.orders_service = OrdersService(session)
        self.payments_service = PaymentsService(session)
        self.seats_service = SeatsService(session)
        self.session = session

    async def generate_receipt(self, order_id: int, user_id: int) -> str:
        async with self.session.begin():
            order = await self.orders_service.lock_and_fetch_order(order_id=order_id)
            if order.user_id != user_id:
                raise orders_exceptions.ORDER_NOT_FOUND

            if order.status in [
                OrderStatuses.NOT_PAID,
                OrderStatuses.COMPLETE,
                OrderStatuses.REFUND,
                OrderStatuses.CANCELED,
            ]:
                raise exceptions.TICKER_PRINT_RESTRICTED

            payment = await self.payments_service.get_order_payments(order.id)[0]

            schedule_date = date_utils.create_datetime(
                order.schedule.day_id,
                order.schedule.year,
                order.schedule.time,
            )

            order_seats = await self.seats_service.get_order_seats(order.id)
            seats: list[TicketSeatTemplateData] = [
                {
                    "row": seat.row,
                    "column": seat.column,
                    "type": seat.type.value,
                    "price": (
                        order.schedule.film.price
                        * order.schedule.hall.price_factor
                        * seat.price_factor
                    )
                    // 100,
                }
                for seat in order_seats
            ]

            amount = sum([seat["price"] for seat in seats])

            template_data: ReceiptTemplateData = {
                "region": order.office.region.title,
                "branch_name": order.office.title,
                "branch_address": order.office.address,
                "hall_name": order.schedule.hall.title,
                "hall_type": "STANDART",
                "movie_title": order.schedule.film.title,
                "show_date": schedule_date.strftime("%d.%m.%Y"),
                "show_time": schedule_date.strftime("%H:%M"),
                "tickets": seats,
                "total": amount,
                "payment_method": "Карта •••• 1234",
                "payment_date": payment.created_at.strftime("%d.%m.%Y"),
                "payment_time": payment.created_at.strftime("%H:%M:%S"),
                "transaction_id": "CHK789456123",
                "generated_at": date_utils.get_now().strftime("%d.%m.%Y %H:%M:%S"),
            }

        return await ReceiptDocument.render(template_data)

    async def generate_ticket(self, order_id: int, user_id: int) -> str:
        async with self.session.begin():
            order = await self.orders_service.lock_and_fetch_order(order_id)
            if order.user_id != user_id:
                raise orders_exceptions.ORDER_NOT_FOUND

            if order.status in [
                OrderStatuses.NOT_PAID,
                OrderStatuses.CANCELED,
            ]:
                raise exceptions.RECEIPT_PRINT_RESTRICTED

            schedule_date = date_utils.create_datetime(
                order.schedule.day_id,
                order.schedule.year,
                order.schedule.time,
            )
            order_seats = await self.seats_service.get_order_seats(order.id)
            template_data: TicketTemplateData = {
                "region": order.office.region.title,
                "branch_name": order.office.title,
                "branch_address": order.office.address,
                "movie_title": order.schedule.film.title,
                "showtime_date": schedule_date.strftime("%d.%m.%Y"),
                "showtime_time": schedule_date.strftime("%H:%M"),
                "seats": [
                    f"{seat.row} ряд {seat.column} место" for seat in await order_seats
                ],
            }

        return await TicketDocument.render(template_data)
