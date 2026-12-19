# noqa: CPY001
import datetime as dt

import pydantic
from backend.src.core.base.dto import BaseDto


class UserResponseDto(BaseDto):
    id: int = pydantic.Field(
        alias="id",
        title="ID пользователя",
    )
    first_name: str = pydantic.Field(
        alias="firstName",
        title="Имя",
    )
    last_name: str | None = pydantic.Field(
        alias="lastName",
        title="Фамилия",
    )
    phone: str = pydantic.Field(
        alias="phone",
        title="Фамилия",
        max_length=20,
    )
    email: str | None = pydantic.Field(
        alias="email",
        title="Эл.почта",
    )
    avatar: str | None = pydantic.Field(
        alias="avatar",
        title="Фото профиля",
    )
    registration_date: dt.datetime = pydantic.Field(
        alias="registrationDate",
        title="Дата регистрации",
    )

    @pydantic.field_validator("avatar")
    @classmethod
    def avatar_url_normalize(cls, value: str) -> str:
        return f"http://localhost:8080/media/{value}"

class EditProfileRequestDto(BaseDto):
    """Модель редактирования профиля авторизованного пользователя."""

    first_name: str = pydantic.Field(
        alias="firstName",
        title="Имя",
    )

    last_name: str | None = pydantic.Field(
        alias="lastName",
        default=None,
        title="Фамилия",
    )

    avatar: str | None = pydantic.Field(
        alias="avatar",
        default=None,
        title="Изображение профиля",
    )

    email: str | None = pydantic.Field(
        alias="email",
        default=None,
        title="E-mail",
    )

class TokenDataResponseDto(BaseDto):
    access_token: str = pydantic.Field(alias="accessToken", title="Токен")
    token_type: str = pydantic.Field(alias="tokenType", title="Тип токена")

class AuthResponseDto(BaseDto):
    token: TokenDataResponseDto = pydantic.Field(alias="token", title="Данные токена")
    user: UserResponseDto = pydantic.Field(alias="user", title="Пользователь")
