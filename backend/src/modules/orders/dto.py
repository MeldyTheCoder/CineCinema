# noqa: CPY001
import datetime as dt

import pydantic
from backend.src.core import date_utils
from backend.src.core.base.dto import BaseDto
from backend.src.modules.offices.dto import OfficeResponseDto
from backend.src.modules.orders.models import OrderStatuses
from backend.src.modules.payments.models import PaymentMethods
from backend.src.modules.schedule.dto import ScheduleResponseDto
from backend.src.modules.seats.dto import SeatsListResponseDto


class OrderResponseDto(BaseDto):
    """Модель валидации заказа."""

    id: int = pydantic.Field(alias="id", title="ID заказа")
    schedule: ScheduleResponseDto = pydantic.Field(alias="schedule", title="Расписание")
    seats: SeatsListResponseDto = pydantic.Field(
        alias="seats",
        title="Места в зале, привязанные к заказу",
    )
    user_id: int = pydantic.Field(
        alias="userId",
        title="Пользователь (владелец заказа)",
    )
    office: OfficeResponseDto = pydantic.Field(
        alias="office",
        title="Филиал, привязанный к заказу",
    )
    status: OrderStatuses = pydantic.Field(
        alias="status",
        title="Статус заказа",
    )
    date_created: dt.datetime = pydantic.Field(
        alias="dateCreated",
        title="Дата формирования заказа",
        default=date_utils.get_now,
    )
    price: int = pydantic.Field(
        alias="price",
        title="Стоимость заказа",
        ge=0,
        default=0,
    )


class OrdersListResponseDto(pydantic.RootModel[list[OrderResponseDto]]):
    root: list[OrderResponseDto]


class CreditCardDto(BaseDto):
    """Модель карты пользователя."""

    number: str = pydantic.Field(alias="number", title="Номер карты")
    date_expires: str = pydantic.Field(
        alias="dateExpires",
        title="Срок истечения карты",
    )
    cvv: str = pydantic.Field(
        alias="cvv",
        title="CVV",
    )

    @pydantic.field_validator("date_expires")
    def validate_date_expires(cls, value: str):  # noqa: ANN201, N805
        if "/" not in value:
            msg = "Некорректная дата срока истечения карты."
            raise ValueError(msg)

        month, _ = (int(record) for record in value.split("/", maxsplit=1))
        if month < 0 or month > 12:  # noqa: PLR2004
            msg = "Месяц даты истечения карты должен быть между 1 и 12 включительно."
            raise ValueError(
                msg,
            )

        return value

    @pydantic.field_validator("cvv")
    def validate_cvv(cls, value: str):  # noqa: ANN201, N805
        if len(value) < 3 or len(value) > 4:  # noqa: PLR2004
            msg = "Некорректный CVV код."
            raise ValueError(msg)

        if not value.isdigit():
            msg = "Значение должно быть целым числом."
            raise ValueError(msg)

        return value

    @pydantic.field_validator("number")
    def validate_card_number(cls, value: str):  # noqa: ANN201, N805
        if len(value) != 4 * 4:
            msg = "Неверный номер карты"
            raise ValueError(msg)

        if not value.isdigit():
            msg = "Значение номера карты должно быть целым числом."
            raise ValueError(msg)

        return value

class PaymentDataDto(BaseDto):
    """Модель данных платежа."""

    payment_method: PaymentMethods = pydantic.Field(
        alias="paymentMethod",
        title="Способ оплаты",
    )
    card: CreditCardDto | None = pydantic.Field(
        alias="card",
        title="Данные карты",
        default=None,
    )

    @pydantic.model_validator(mode="after")
    def validate_schema(self):  # noqa: ANN201
        if self.payment_method == "card" and self.card is None:
            msg = "При выборе метода оплаты картой, данные карты должны быть заполнены корректно."  # noqa: E501
            raise ValueError(msg)

        return self


class CreateOrderRequestDto(BaseDto):
    seats: list[int] = pydantic.Field(
        alias="seats",
        title="ID мест",
    )
    schedule: int = pydantic.Field(
        alias="schedule",
        title="ID расписания",
    )
    payment_data: PaymentDataDto = pydantic.Field(
        alias="paymentData",
        title="Данные платежа",
    )

class AddLocalOrderRequestDto(BaseDto):
    order_id: int = pydantic.Field(
        alias="orderId",
        title="Номер заказа",
    )
    price: int = pydantic.Field(
        alias="price",
        title="Цена заказа",
    )

class UserOrdersRequestDto(BaseDto):
    page: int | None = pydantic.Field(
        alias="page",
        default=None,
        title="Страница",
    )

    search: str | None = pydantic.Field(
        alias="search",
        default=None,
        title="Строка поиска",
    )

    status: OrderStatuses | None = pydantic.Field(
        alias="status",
        default=None,
        title="Статус заказа",
    )
