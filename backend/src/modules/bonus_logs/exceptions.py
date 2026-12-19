# noqa: CPY001
import fastapi

NOT_ENOUGH_BONUSES = fastapi.HTTPException(
    detail="Недостаточно средств на бонусном балансе пользователя для проведения операции.",  # noqa: E501
    status_code=400,
)
