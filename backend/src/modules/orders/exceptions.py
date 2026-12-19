# noqa: CPY001
import fastapi

ORDER_NOT_FOUND = fastapi.HTTPException(
    detail="Запрашиваемый Вами заказ не найден!",
    status_code=404,
)
ORDER_ALREADY_CANCELED = fastapi.HTTPException(
    detail="Заказ уже отменен.",
    status_code=400,
)

ORDER_CANCEL_RESTRICTED = fastapi.HTTPException(
    detail="Нельзя отменить оплаченный или завершенный заказ.",
    status_code=400,
)

ORDER_REFUND_RESTRICTED = fastapi.HTTPException(
    detail="Нельзя оформить возврат на отмененные и неоплаченные заказы.",
    status_code=400,
)
