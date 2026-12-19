# noqa: CPY001
from backend.src.core.base.services import BaseService, transaction_only
from backend.src.modules.orders.models import Order, OrderStatuses
from backend.src.modules.payments import exceptions
from backend.src.modules.payments.models import Payment, PaymentMethods, PaymentStatuses
from backend.src.modules.payments.repository import PaymentsRepository


class PaymentsService(BaseService[PaymentsRepository]):
    repository_class = PaymentsRepository

    @transaction_only
    async def create_order_payment(
        self,
        order_id: int,
        amount: int,
        payment_method: PaymentMethods,
    ) -> Payment:
        return await self.repository.create(
            order_id=order_id,
            amount=amount,
            payment_method=payment_method,
            status=PaymentStatuses.PENDING,
        )

    @transaction_only
    async def mark_payment_as_paid(self, payment_id: int) -> bool:
        payment = await self.repository.fetch_one_or_none(
            Payment.id == payment_id,
            with_for_update=True,
        )
        if not payment:
            raise exceptions.PAYMENT_NOT_FOUND

        if payment.status in [
            PaymentStatuses.SUCCEEDED,
            PaymentStatuses.REFUNDED,
        ]:
            raise exceptions.PAYMENT_ALREADY_CLOSED

        await self.repository.update(
            Payment.id == payment.id,
            status=PaymentStatuses.SUCCEEDED,
        )

        return True

    @transaction_only
    async def mark_payment_as_refund(self, payment_id: int) -> bool:
        payment = await self.repository.fetch_one_or_none(
            Payment.id == payment_id,
            with_for_update=True,
        )
        if not payment:
            raise exceptions.PAYMENT_NOT_FOUND

        if payment.status in [
            PaymentStatuses.SUCCEEDED,
            PaymentStatuses.REFUNDED,
        ]:
            raise exceptions.PAYMENT_ALREADY_CLOSED

        await self.repository.update(
            Payment.id == payment.id,
            status=PaymentStatuses.REFUNDED,
        )

        return True

    async def get_order_bonus_payments(
        self,
        order_id: int,
    ) -> list[Payment]:
        return await self.repository.fetch_all(
            Payment.payment_method == PaymentMethods.BONUSES,
            Order.id == order_id,
        )

    async def get_order_payments(
        self,
        order_id: int,
    ) -> list[Payment]:
        payments = await self.repository.fetch_all(Order.id == order_id)
        if not payments:
            raise exceptions.PAYMENTS_NOT_FOUND
        return payments

    async def is_paid(self, payment_id: int) -> bool:
        payment = await self.repository.fetch_one_or_none(
            Payment.status == PaymentStatuses.SUCCEEDED,
            Payment.order.has(Order.status == OrderStatuses.PAID),
            Payment.id == payment_id,
        )
        return bool(payment)

    async def get_success_url(self, payment_id: int) -> str:
        payment = await self.repository.fetch_one_or_none(
            Payment.id == payment_id,
        )
        if not payment:
            raise exceptions.PAYMENT_NOT_FOUND

        match payment.payment_method:
            case PaymentMethods.CARD:
                return "/success-payment/"
            case PaymentMethods.CASH:
                return "/cash-payment-instruction/"
            case PaymentMethods.BONUSES:
                return "/success-payment/"

        return "/"
