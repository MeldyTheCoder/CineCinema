# noqa: CPY001
from backend.src.core.base.repositories import BaseRepository
from backend.src.modules.actors.models import Actor


class ActorsRepository(BaseRepository[Actor]):
    model = Actor
