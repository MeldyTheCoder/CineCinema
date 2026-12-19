# noqa: CPY001
from backend.src.core.base.repositories import BaseRepository
from backend.src.modules.users.models import User


class UsersRepository(BaseRepository):
    model = User
