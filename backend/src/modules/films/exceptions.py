# noqa: CPY001
import fastapi

FILM_NOT_FOUND = fastapi.HTTPException(
    detail="Запрашиваемый Вами фильм не найден!",
    status_code=404,
)

GENRE_NOT_FOUND = fastapi.HTTPException(
    detail="Запрашиваемый Вами жанр не найден!",
    status_code=404,
)
