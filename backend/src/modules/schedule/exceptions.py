import fastapi  # noqa: CPY001

SCHEDULE_NOT_FOUND = fastapi.HTTPException(
    detail="Запрашиваемое Вами расписание не найден!",
    status_code=404,
)
