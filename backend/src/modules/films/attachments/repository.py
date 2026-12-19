# noqa: CPY001
from backend.src.core.base.repositories import BaseRepository
from backend.src.modules.films.models import FilmAttachment


class FilmAttachmentsRepository(BaseRepository[FilmAttachment]):
    model = FilmAttachment
