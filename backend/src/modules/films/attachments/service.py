# noqa: CPY001

from backend.src.core.base.services import BaseService
from backend.src.modules.films.attachments.repository import FilmAttachmentsRepository
from backend.src.modules.films.models import FilmAttachment


class FilmAttachmentsService(BaseService[FilmAttachmentsRepository]):
    repository_class = FilmAttachmentsRepository

    async def get_film_attachments(self, film_id: int) -> list[FilmAttachment]:
        return await self.repository.fetch_all(
            FilmAttachment.film_id == film_id,
        )
