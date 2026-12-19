# noqa: CPY001
from pathlib import Path

import sqlalchemy
from backend.src.core import settings
from backend.src.core.base.services import BaseService
from backend.src.modules.sso import exceptions as sso_exceptions
from backend.src.modules.sso.service import SsoService
from backend.src.modules.users import exceptions
from backend.src.modules.users.models import User
from backend.src.modules.users.repository import UsersRepository


class UsersService(BaseService[UsersRepository]):
    """Сервис для работы с пользователями."""  # noqa: RUF002

    repository_class = UsersRepository

    def __init__(self, session: sqlalchemy.ext.asyncio.AsyncSession) -> None:
        """Initialize the UsersService with a UsersRepository instance."""
        super().__init__(session)
        self.sso_service = SsoService(session)

    async def get_user_by_phone(
        self,
        phone: str,
        *,
        raise_not_exists: bool = True,
    ) -> User:
        user = await self.repository.fetch_one_or_none(User.phone == phone)
        if not user and raise_not_exists:
            raise exceptions.USER_NOT_FOUND
        return user

    async def validate_registration_sms_code(  # noqa: ANN201
        self,
        phone: str,
        code: str,
        first_name: str,
    ):
        async with self.repository.transaction():
            """Проверка СМС-кода на этапе регистрации пользователя."""  # noqa: RUF001
            user = self.get_user_by_phone(phone=phone, raise_not_exists=False)
            if user:
                raise exceptions.USER_ALREADY_REGISTERED_EXCEPTION

            code_valid = await self.sso_service.check_phone_code(
                phone=phone,
                code_input=code,
            )
            if not code_valid:
                raise sso_exceptions.INVALID_CODE

            user = await self.repository.create(phone=phone, first_name=first_name)
        return await self.sso_service.create_access_token(phone=user.phone)

    async def get_user_by_id(self, user_id: int) -> User | None:
        user = await self.repository.fetch_one_or_none(User.id == user_id)
        if not user:
            raise exceptions.USER_NOT_FOUND
        return user

    async def lock_and_fetch_user(self, user_id: int) -> User | None:
        user = await self.repository.fetch_one_or_none(
            User.id == user_id, with_for_update=True,
        )
        if not user:
            raise exceptions.USER_NOT_FOUND
        return user

    async def send_sms(self, phone: str) -> bool:
        """Отправка СМС-кода авторизации пользователю."""  # noqa: RUF002
        await self.sso_service.generate_phone_code(phone=phone)
        return True

    async def validate_auth_sms_code(self, phone: str, code: str) -> dict:
        """Проверка СМС-кода авторизации пользователя."""  # noqa: RUF002
        user = await self.get_user_by_phone(phone=phone, raise_not_exists=True)
        code_valid = await self.sso_service.check_phone_code(
            phone=phone,
            code_input=code,
        )
        if code_valid:
            return self.sso_service.create_access_token(phone=user.phone)

        raise sso_exceptions.INVALID_CODE

    async def edit_profile(
        self,
        user_id: int,
        first_name: str | None = None,
        last_name: str | None = None,
        email: str | None = None,
    ) -> None:
        """Запрос на редактирование профиля пользователя."""
        update_args = {}

        if first_name:
            update_args.setdefault("first_name", first_name)
        if last_name:
            update_args.setdefault("last_name", last_name)
        if email:
            update_args.setdefault("email", email)

        async with self.repository.transaction():
            return await self.repository.update(
                User.id == user_id,
                **update_args,
            )

    async def set_user_avatar(
        self,
        user_id: int,
        filename: str,
        file_bytes: bytes,
    ) -> str:
        avatar_related_name = f"user_{user_id}.{filename.rsplit('.', maxsplit=1)[-1]}"
        avatar_path = settings.AVATAR_ROOT / avatar_related_name
        avatar_path_relative = avatar_path.relative_to(settings.MEDIA_ROOT)

        with Path.open(avatar_path, "wb") as f:
            f.write(file_bytes)
        async with self.repository.transaction():
            await self.repository.update(
                User.id == user_id,
                avatar=avatar_path_relative,
            )

        return avatar_path_relative
