# noqa: CPY001
from pydantic import BaseModel


def generate_pydantic_camel_alias(alias: str) -> str:
    return alias[0].lower + alias[1:].replace("_", "")


class BaseDto(BaseModel):
    """Базовая модель pydantic."""

    class Config:  # noqa: D106
        alias_generator = generate_pydantic_camel_alias  # snake_case → camelCase
        from_attributes = True
        extra = "ignore"
        populate_by_name = (
            True  # Разрешает использовать как исходные имена, так и алиасы
        )
