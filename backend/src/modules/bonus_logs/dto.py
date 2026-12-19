# noqa: CPY001
import datetime as dt

import pydantic
from backend.src.core import date_utils
from backend.src.core.base.dto import BaseDto
from backend.src.modules.bonus_logs.models import BonusLogType
from backend.src.modules.orders.dto import OrderResponseDto
from backend.src.modules.users.dto import UserResponseDto


class BonusesLevelInfoResponseDto(BaseDto):
    level: int = pydantic.Field(
        alias="level",
        title="Текущий уровень",
    )
    current_xp: int = pydantic.Field(
        alias="currentXp",
        title="Кол-во опыта",
    )
    next_level_xp: int = pydantic.Field(
        alias="nextLevelXp",
        title="Кол-во опыта до следующего уровня",
    )
    progress: int = pydantic.Field(
        alias="progress",
        title="Прогресс до следующего уровня, %",
        ge=0,
        le=100,
    )

class BonusesInfoResponseDto(BaseDto):
    level_info: BonusesLevelInfoResponseDto = pydantic.Field(
        alias="levelInfo",
        title="Информация об уровне",  # noqa: RUF001
    )
    available_bonuses: int = pydantic.Field(
        alias="availableBonuses",
        title="Кол-во доступных бонусов",
    )

class BonusLogResponseDto(BaseDto):
    id: int = pydantic.Field(
        alias="id",
        title="ID записи",
    )
    bonuses: int = pydantic.Field(
        alias="bonuses",
        title="Кол-во бонусов",
        ge=1,
    )
    type: BonusLogType = pydantic.Field(
        alias="type",
        title="Тип операции над бонусами",
        default=BonusLogType.DEPOSIT,
    )
    order: OrderResponseDto = pydantic.Field(
        alias="order",
        title="Заказ, по которому были зачислены бонусы",
    )
    user: UserResponseDto = pydantic.Field(
        alias="user",
        title="Пользователь, запись которому принадлежит",
    )
    date_created: dt.datetime = pydantic.Field(
        alias="dateCreated",
        title="Дата создания записи",
        default=date_utils.get_now,
    )


class BonusLogsListResponseDto(pydantic.RootModel[list[BonusLogResponseDto]]):
    root: list[BonusLogResponseDto]
