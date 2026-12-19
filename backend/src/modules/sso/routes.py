# noqa: CPY001
from typing import Annotated

import fastapi
from backend.src.modules.sso.dto import SendSmsRequestDto
from backend.src.modules.users.dependencies import CurrentUserDep, UsersServiceDep

router = fastapi.APIRouter(prefix="/sso", tags=["Авторизация и регистрация"])

@router.post(
    "/registration/send-sms/",
    name="Отправка SMS-кода на номер телефона для регистрации",
)
async def send_sms_unregistered(
    data: SendSmsRequestDto,
    service: UsersServiceDep,
) -> dict:
    """Отправка SMS-кода авторизации пользователю."""
    return await service.send_sms_unregistered(data.phone)
