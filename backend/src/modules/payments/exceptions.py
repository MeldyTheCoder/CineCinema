# noqa: CPY001
import fastapi

PAYMENT_ALREADY_CLOSED = fastapi.HTTPException(
    detail="Платеж уже закрыт.",
    status_code=400,
)

PAYMENT_ALREADY_PAID = fastapi.HTTPException(
    detail="Заказ уже оплачен или закрыт.",
    status_code=400,
)

PAYMENTS_NOT_FOUND = fastapi.HTTPException(
    detail="Платежи к заказу не были найдены.",
    status_code=404,
)

PAYMENT_NOT_FOUND = fastapi.HTTPException(
    detail="Платеж с указанным идентификатором не был найден.",  # noqa: RUF001
    status_code=404,
)
