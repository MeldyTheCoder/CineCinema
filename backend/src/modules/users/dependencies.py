# noqa: CPY001
from typing import Annotated

import fastapi
from backend.src.core.dependencies import SessionDep
from backend.src.modules.sso.dependencies import SsoServiceDep, SsoTokenDep
from backend.src.modules.users import exceptions
from backend.src.modules.users.models import User
from backend.src.modules.users.service import UsersService


async def get_users_service(
    session: SessionDep,
) -> UsersService:
    return UsersService(session)


UsersServiceDep = Annotated[UsersService, fastapi.Depends(get_users_service)]


async def get_current_user(  # noqa: ANN201
    token: SsoTokenDep,
    sso_service: SsoServiceDep,
    users_service: UsersServiceDep,
):
    phone = sso_service.check_user_auth(token.credentials)
    user = await users_service.get_user_by_phone(phone=phone, raise_not_exists=False)
    if user is None:
        raise exceptions.INCORRECT_LOGIN_DATA_EXCEPTION

    return user


CurrentUserDep = Annotated[User, fastapi.Depends(get_current_user)]
