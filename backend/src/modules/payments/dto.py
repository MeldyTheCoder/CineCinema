# noqa: CPY001
import datetime as dt

import pydantic
from backend.src.core import date_utils
from backend.src.core.base.dto import BaseDto
from backend.src.modules.orders.dto import OrderResponseDto
from backend.src.modules.payments.models import PaymentMethods, PaymentStatuses


class PaymentResponseDto(BaseDto):
    id: int = pydantic.Field(
        alias="id",
        title="ID платежа",
    )
    amount: int = pydantic.Field(
        alias="amount",
        title="Сумма платежа",
    )
    status: PaymentStatuses = pydantic.Field(
        alias="status",
        title="Статус платежа",
        default=PaymentStatuses.PENDING,
    )
    payment_method: PaymentMethods = pydantic.Field(
        alias="paymentMethod",
        title="Платежный метод",
    )
    gateway_id: str = pydantic.Field(
        alias="gatewayId",
        title="ID платежного шлюза",
        max_length=255,
    )
    created_at: dt.datetime = pydantic.Field(
        alias="createdAt",
        title="Дата создания",
        default=date_utils.get_now,
    )
    order: OrderResponseDto = pydantic.Field(
        alias="order",
        title="Привязанный заказ",
    )

class PaymentsListResponseDto(pydantic.RootModel[list[PaymentResponseDto]]):
    root: list[PaymentResponseDto]
