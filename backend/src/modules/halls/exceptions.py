# noqa: CPY001
import fastapi

HALL_NOT_FOUND = fastapi.HTTPException(
    detail="Запрашиваемый Вами зал не найден!",
    status_code=404,
)
