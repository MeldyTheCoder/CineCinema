# noqa: CPY001
import fastapi

OFFICE_NOT_FOUND = fastapi.HTTPException(
    detail="Запрашиваемый Вами офис не найден!",
    status_code=404,
)
