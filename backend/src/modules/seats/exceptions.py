# noqa: CPY001

import fastapi

SEAT_NOT_FOUND = fastapi.HTTPException(
    detail="Запрашиваемое Вами место в зале не найдено.",
    status_code=404,
)

SEAT_UNAVAILABLE = lambda seat_id: fastapi.HTTPException(  # noqa: E731
    detail=f"Данное место ({seat_id}) недоступно для бронирования.",
    status_code=400,
)
