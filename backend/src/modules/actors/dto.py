# noqa: CPY001
import pydantic
from backend.src.core.base.dto import BaseDto


class ActorResponseDto(BaseDto):
    id: int = pydantic.Field(alias="id", title="ID актера")
    first_name: str = pydantic.Field(
        alias="firstName",
        title="Имя",
    )
    last_name: str = pydantic.Field(
        max_length=50,
        alias="lastName",
        title="Фамилия",
    )

    photo_url: str = pydantic.Field(
        alias="photoUrl",
        title="URL фотографии актера для афиши",
    )

class ActorsListResponseDto(pydantic.RootModel[list[ActorResponseDto]]):
    root: list[ActorResponseDto]
