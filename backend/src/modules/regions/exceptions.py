# noqa: CPY001
import fastapi

REGION_NOT_FOUND = fastapi.HTTPException(
    detail="Запрашиваемый Вами регион не найден!",
    status_code=404,
)
