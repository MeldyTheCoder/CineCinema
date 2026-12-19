# noqa: CPY001
import fastapi

TICKER_PRINT_RESTRICTED = fastapi.HTTPException(
    detail="Печать билета запрещена, потому что заказ уже закрыт.",
    status_code=400,
)

RECEIPT_PRINT_RESTRICTED = fastapi.HTTPException(
    detail="Печать чека запрещена, потому что заказ не был оплачен или отменен.",
    status_code=400,
)

