# noqa: CPY001
from typing import Annotated

import fastapi
from backend.src.modules.sso.dto import (
    SendSmsRequestDto,
    ValidateRegistrationSmsRequestDto,
    ValidateSmsRequestDto,
)
from backend.src.modules.users.dependencies import CurrentUserDep, UsersServiceDep
from backend.src.modules.users.dto import (
    EditProfileRequestDto,
    TokenDataResponseDto,
    UserResponseDto,
)

router = fastapi.APIRouter(prefix="/users", tags=["Пользователи"])


@router.post("/registration/validate-sms/", name="Валидация СМС-кода и регистрация")  # noqa: RUF001
async def validate_registration_sms_code(  # noqa: ANN201
    data: ValidateRegistrationSmsRequestDto,
    service: UsersServiceDep,
):
    """Проверка СМС-кода на этапе регистрации пользователя."""  # noqa: RUF002
    return await service.validate_registration_sms_code(
        data.phone,
        data.code,
        data.first_name,
    )


@router.post("/send-sms/", name="Отправка CMC-кода на номер телефона")
async def send_auth_sms(data: SendSmsRequestDto, service: UsersServiceDep) -> bool:
    """Отправка SMS-кода авторизации пользователю."""
    return await service.send_sms(data.phone)


@router.post("/auth/validate-sms/", name="Валидация СМС-кода и выдача токена")  # noqa: RUF001
async def validate_auth_sms_code(
    data: ValidateSmsRequestDto,
    service: UsersServiceDep,
) -> TokenDataResponseDto:
    """Проверка СМС-кода авторизации пользователя."""  # noqa: RUF002
    access_token, token_type = await service.validate_auth_sms_code(
        data.phone,
        data.code,
    )
    return TokenDataResponseDto(access_token=access_token, token_type=token_type)


@router.get("/me/", name="Получить данные пользователя по токену")
async def get_me(user: CurrentUserDep) -> UserResponseDto:
    """Вывод данных пользователя по токену."""
    return user


@router.post("/edit/", name="Редактирование профиля")
async def edit_profile(
    user: CurrentUserDep,
    data: EditProfileRequestDto,
    service: UsersServiceDep,
) -> UserResponseDto:
    """Запрос на редактирование профиля пользователя."""
    return await service.edit_profile(
        user.id,
        data.first_name,
        data.last_name,
        data.email,
    )


@router.post("/avatar/", name="Установить аватар пользователю")
async def set_avatar(  # noqa: ANN201
    user: CurrentUserDep,
    file: Annotated[fastapi.UploadFile, fastapi.File()],
    service: UsersServiceDep,
):
    """Установка и изменения аватара."""
    return await service.set_user_avatar(user.id, file.filename, file.file.read())
