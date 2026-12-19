# noqa: CPY001
from backend.src.core.base.services import BaseService
from backend.src.modules.actors.models import Actor
from backend.src.modules.actors.repository import ActorsRepository


class ActorsService(BaseService[ActorsRepository]):
    repository_class = ActorsRepository

    async def get_actors(self) -> list[Actor]:
        return await self.repository.fetch_all()
