# noqa: CPY001
from backend.src.core.base.services import BaseService
from backend.src.modules.bonus_logs.service import BonusLogsService
from backend.src.modules.films.models import Film
from backend.src.modules.halls.models import Hall
from backend.src.modules.offices.models import Office
from backend.src.modules.orders import exceptions
from backend.src.modules.orders.models import Order, OrderStatuses
from backend.src.modules.orders.repository import OrdersRepository
from backend.src.modules.payments.models import Payment, PaymentMethods
from backend.src.modules.payments.service import PaymentsService
from backend.src.modules.schedule.models import Schedule
from backend.src.modules.schedule.service import ScheduleService
from backend.src.modules.seats import exceptions as seats_exceptions
from backend.src.modules.seats.service import SeatsService
from backend.src.modules.users.models import User
from backend.src.modules.users.service import UsersService
from sqlalchemy import desc
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.orm import selectinload


class OrdersService(BaseService[OrdersRepository]):
    repository_class = OrdersRepository

    def __init__(self, session: AsyncSession) -> None:
        """Initialize order services with the database session."""
        super().__init__(session)
        self.seats_service = SeatsService(session)
        self.schedule_service = ScheduleService(session)
        self.payments_service = PaymentsService(session)
        self.bonuses_service = BonusLogsService(session)
        self.users_service = UsersService(session)

    async def get_by_id(self, order_id: int) -> Order:
        order = await self.repository.fetch_one_or_none(Order.id == order_id)
        if not order:
            raise exceptions.ORDER_NOT_FOUND
        return order

    async def lock_and_fetch_order(self, order_id: int) -> Order | None:
        order = await self.repository.fetch_one_or_none(
            Order.id == order_id, with_for_update=True,
        )
        if not order:
            raise exceptions.ORDER_NOT_FOUND
        return order

    async def create_order(
        self,
        schedule_id: int,
        seats_ids: list[int],
        user_id: int,
        payment_method: PaymentMethods,
    ) -> tuple[Order, Payment]:
        """Создание заказа на фильм, зал, время и место."""
        async with self.repository.transaction():
            schedule = await self.schedule_service.get_by_id(schedule_id=schedule_id)
            seats_available = await self.seats_service.get_available_seats_for_schedule(
                schedule_id=schedule_id,
                seats_ids=seats_ids,
            )
            if len(seats_ids) > len(seats_available):
                raise seats_exceptions.SEAT_UNAVAILABLE

            total_price = sum(
                schedule.film.price * schedule.hall.price_factor * seat.price_factor
                for seat in seats_available
            )

            order = await self.repository.create(
                schedule_id=schedule.id,
                user_id=user_id,
                office_id=schedule.hall.office.id,
                status=OrderStatuses.NOT_PAID,
                price=total_price,
            )

            await self.repository.add_seats(seats_available)

            payment = await self.payments_service.create_order_payment(
                order_id=order.id,
                amount=total_price,
                payment_method=payment_method,
            )

        return order, payment

    async def cancel_order(self, user_id: int, order_id: int) -> Order:
        async with self.repository.transaction():
            order = await self.lock_and_fetch_order(order_id=order_id)
            user = await self.users_service.lock_and_fetch_user(user_id=user_id)

            if order.user_id != user.id:
                raise exceptions.ORDER_NOT_FOUND

            if order.status == OrderStatuses.CANCELED:
                raise exceptions.ORDER_ALREADY_CANCELED

            if order.status != OrderStatuses.NOT_PAID:
                raise exceptions.ORDER_CANCEL_RESTRICTED

            return await self.repository.update(
                Order.id == order_id,
                status=OrderStatuses.CANCELED,
                options=(selectinload(Order.user),),
            )

    async def refund_order(self, order_id: int, user_id: int) -> Order:
        async with self.repository.transaction():
            order = await self.lock_and_fetch_order(order_id=order_id)
            user = await self.users_service.lock_and_fetch_user(user_id=user_id)

            if order.user_id != user.id:
                raise exceptions.ORDER_NOT_FOUND

            if order.status not in [
                OrderStatuses.PAID,
                OrderStatuses.POSTPONED,
                OrderStatuses.COMPLETE,
            ]:
                raise exceptions.ORDER_REFUND_RESTRICTED

            order_payments = await self.payments_service.get_order_payments(
                order_id=order_id,
            )
            async for payment in order_payments:
                await self.payments_service.mark_payment_as_refund(
                    payment_id=payment.id,
                )

            bonus_payments = await self.payments_service.get_order_bonus_payments(
                order_id=order.id,
            )
            async for payment in bonus_payments:
                await self.bonuses_service.deposit_bonuses(
                    order_id=order_id,
                    user_id=user_id,
                    amount=payment.amount,
                )

            return await self.repository.update(
                Order.id == order_id,
                status=OrderStatuses.REFUND,
            )

    async def set_order_paid(self, order_id: int, user_id: int) -> Order:
        async with self.repository.transaction():
            order = await self.lock_and_fetch_order(order_id=order_id)
            user = await self.users_service.lock_and_fetch_user(user_id=user_id)

            if order.user_id != user.id:
                raise exceptions.ORDER_NOT_FOUND

            if order.status in [
                OrderStatuses.PAID,
                OrderStatuses.REFUND,
                OrderStatuses.COMPLETE,
                OrderStatuses.CANCELED,
            ]:
                raise exceptions.PAYMENT_ALREADY_PAID

            payments = self.payments_service.get_order_payments(order_id=order.id)

            async for payment in payments:
                match payment.payment_method:
                    case PaymentMethods.BONUSES:
                        await self.bonuses_service.withdrawal_bonuses(
                            order_id=order.id,
                            user_id=user.id,
                            amount=payment.amount,
                        )

                    case PaymentMethods.CARD:
                        await self.bonuses_service.deposit_bonuses(
                            order_id=order.id,
                            user_id=user.id,
                            price_sum=payment.amount,
                        )
                await self.payments_service.mark_payment_as_paid(payment_id=payment.id)
            return await self.repository.update(
                Order.id == order.id,
                status=OrderStatuses.PAID,
            )

    async def add_user_local_order(
        self,
        order_id: int,
        price: int,
        user_id: int,
    ) -> Order:
        """Добавление офлайн-заказа в систему - обновление списка заказа пользователей."""  # noqa: E501
        async with self.repository.transaction():
            order = await self.repository.fetch_one_or_none(
                Order.id == order_id,
                Order.price == price,
                User.id.is_(None),
                with_for_update=True,
            )

            if not order:
                raise exceptions.ORDER_NOT_FOUND

            await self.bonuses_service.deposit_bonuses(
                order_id=order.id,
                user_id=user_id,
                price_sum=order.price,
            )

            return await self.repository.update(Order.id == order_id, user_id=user_id)

    async def get_user_orders(
        self,
        user_id: int,
        page: int = 0,
        search: str = "",
        status: OrderStatuses = None,
    ) -> list[Order]:
        conditions = [
            Order.user_id == user_id,
        ]
        if status:
            conditions.append(
                Order.status == status,
            )
        if search:
            conditions.append(
                Order.schedule.has(
                    Schedule.film.has(
                        Film.title.icontains(search),
                    ),
                ),
            )

        return await self.repository.fetch_all(
            *conditions,
            order_by=(desc(Order.date_created),),
            options=(
                selectinload(Order.seats),
                selectinload(Order.schedule).options(
                    selectinload(Schedule.film).selectinload(Film.genres),
                    selectinload(Schedule.hall)
                    .selectinload(Hall.office)
                    .joinedload(Office.region),
                ),
            ),
        )
