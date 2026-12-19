import fastapi  # noqa: CPY001

INCORRECT_LOGIN_DATA_EXCEPTION = fastapi.HTTPException(
    detail="Неверные данные для входа.",
    status_code=401,
)

INCORRECT_REGISTRATION_DATA_EXCEPTION = fastapi.HTTPException(
    detail="Неверные данные для регистрации.",
    status_code=405,
)

USER_ALREADY_REGISTERED_EXCEPTION = fastapi.HTTPException(
    detail="Данный пользователь уже зарегистрирован.",
    status_code=405,
)

PASSWORD_INVALID = fastapi.HTTPException(
    detail="Неверный старый пароль!",
    status_code=400,
)

USER_NOT_FOUND = fastapi.HTTPException(
    detail="Пользователь не найден.",
    status_code=404,
)
