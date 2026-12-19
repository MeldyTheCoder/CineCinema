# noqa: CPY001
from typing import Annotated

import fastapi
from backend.src.core.dependencies import SessionDep
from backend.src.modules.bonus_logs.service import BonusLogsService


async def get_bonus_logs_service(
    session: SessionDep,
) -> BonusLogsService:
    return BonusLogsService(session)


BonusLogsServiceDep = Annotated[
    BonusLogsService, fastapi.Depends(get_bonus_logs_service),
]
