# noqa: CPY001
from backend.src.core import date_utils
from backend.src.core.base.services import BaseService
from backend.src.modules.films import exceptions
from backend.src.modules.films.models import AgeRestriction, Film, Genre
from backend.src.modules.films.repository import FilmsRepository
from sqlalchemy.orm import selectinload


class FilmsService(BaseService[FilmsRepository]):
    repository_class = FilmsRepository

    async def get_current_films(self) -> list[Film]:
        current_date = date_utils.get_now()

        return await self.repository.fetch_all(
            Film.active_date_from <= current_date,
            Film.active_date_to >= current_date,
            options=(selectinload(Film.genres),),
        )

    async def get_by_id(self, film_id: int) -> Film:
        film = await self.repository.fetch_one_or_none(
            Film.id == film_id,
            options=(
                selectinload(Film.genres),
            ),
        )
        if not film:
            raise exceptions.FILM_NOT_FOUND
        return film

    async def search_films(
        self,
        search_string: str | None = None,
        age_restriction: AgeRestriction = None,
        rating_from: int | None = None,
        rating_to: int | None = None,
        genres_ids: list[int] | None = None,
    ) -> list[Film]:
        current_date = date_utils.get_now()

        conditions = [
            Film.active_date_from <= current_date,
            Film.active_date_to >= current_date,
        ]

        if search_string:
            conditions.append(
                Film.title.icontains(search_string.lower()),
            )
        if age_restriction:
            conditions.append(
                Film.age_restriction >= age_restriction,
            )
        if genres_ids:
            conditions.append(
                Film.genres.any(Genre.id.in_(genres_ids)),
            )
        if rating_from:
            conditions.append(
                Film.rating >= rating_from,
            )
        if rating_to:
            conditions.append(
                Film.rating <= rating_to,
            )

        return await self.repository.fetch_all(
            *conditions,
            options=(selectinload(Film.genres),),
        )
