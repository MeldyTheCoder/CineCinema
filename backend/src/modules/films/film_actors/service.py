# noqa: CPY001
from backend.src.core.base.services import BaseService
from backend.src.modules.films.film_actors.repository import FilmActorsRepository
from backend.src.modules.films.models import Film, FilmActor
from sqlalchemy.orm import selectinload


class FilmActorsService(BaseService[FilmActorsRepository]):
    repository_class = FilmActorsRepository

    async def get_film_actors(self, film_id: int) -> list[FilmActor]:
        return await self.repository.fetch_all(
            Film.id == film_id,
            options=(selectinload(FilmActor.actor),),
        )
