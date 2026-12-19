# noqa: CPY001
import fastapi
from backend.src.modules.bonus_logs.dependencies import BonusLogsServiceDep
from backend.src.modules.bonus_logs.dto import (
    BonusesInfoResponseDto,
    BonusLogsListResponseDto,
)
from backend.src.modules.users.dependencies import CurrentUserDep

router = fastapi.APIRouter(
    prefix="/bonuses",
    tags=["Бонусная программа"],
)


@router.get("/", name="Получить список зачислений/списаний бонусов")
async def get_bonus_logs(
    user: CurrentUserDep,
    service: BonusLogsServiceDep,
) -> BonusLogsListResponseDto:
    return await service.get_user_logs(user_id=user.id)


@router.get("/info", name="Получить статистику по бонусной программе")
async def get_bonus_info(
    user: CurrentUserDep, service: BonusLogsServiceDep,
) -> BonusesInfoResponseDto:
    return await service.get_info_for_user(user_id=user.id)
