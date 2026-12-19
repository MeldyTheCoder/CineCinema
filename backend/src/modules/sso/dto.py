# noqa: CPY001
import re

import pydantic
from backend.src.core.base.dto import BaseDto
from backend.src.modules.sso import exceptions
from backend.src.modules.users.dto import UserResponseDto


class SendSmsRequestDto(BaseDto):
    """Модель валидации формы отправки смс на авторизацию."""

    phone: str = pydantic.Field(alias="phone", title="Номер телефона")

    @pydantic.field_validator("phone")
    def validate_phone(cls, phone: str) -> str:  # noqa: N805
        if not (re.match(r"\d{11}", phone)):
            raise exceptions.INVALID_PHONE_FORMAT

        return phone


class ValidateSmsRequestDto(BaseDto):
    """Модель валидации формы ввода смс кода на авторизации."""

    phone: str = pydantic.Field(alias="phone", title="Номер телефона")
    code: str = pydantic.Field(alias="code", title="Код из СМС")  # noqa: RUF001

    @pydantic.field_validator("phone")
    def validate_phone(cls, phone: str) -> str:  # noqa: N805
        if not (re.match(r"\d{11}", phone)):
            raise exceptions.INVALID_PHONE_FORMAT

        return phone

    @pydantic.field_validator("code")
    def validate_code(cls, code: str) -> str:  # noqa: N805
        if not (re.match(r"\d{6}", code)):
            raise exceptions.INVALID_CODE_FORMAT

        return code


class ValidateRegistrationSmsRequestDto(ValidateSmsRequestDto):
    """Модель валидации формы ввода смс на этапе регистрации пользователя."""

    first_name: str = pydantic.Field(alias="firstName", title="Имя")

    @pydantic.field_validator("first_name")
    def validate_name(cls, value: str):  # noqa: ANN201, N805
        if " " in value:
            msg = "В имени не может быть пробелов."  # noqa: RUF001
            raise ValueError(msg)

        return value
