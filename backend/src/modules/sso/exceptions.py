# noqa: CPY001
import fastapi

INVALID_CODE_FORMAT = fastapi.HTTPException(
    detail="Неверный формат кода SMS.",
    status_code=400,
)

INVALID_PHONE_FORMAT = fastapi.HTTPException(
    detail="Неверный формат номера телефона.",
    status_code=400,
)

INVALID_CODE = fastapi.HTTPException(
    detail="Неверно введен код.",
    status_code=400,
)
