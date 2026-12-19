# noqa: CPY001
from backend.src.core.base.repositories import BaseRepository
from backend.src.modules.orders.models import Order
from backend.src.modules.seats.models import Seat


class OrdersRepository(BaseRepository):
    model = Order

    async def add_seats(
        self,
        order: Order,
        seats: list[Seat],
    ) -> None:
        order.seats.extend(seats)
        await self.session.flush()
