from typing import Annotated  # noqa: CPY001

import fastapi
from backend.src.core.dependencies import SessionDep
from backend.src.modules.offices.service import OfficesService


async def get_offices_service(
    session: SessionDep,
) -> OfficesService:
    return OfficesService(session)


OfficesServiceDep = Annotated[
    OfficesService, fastapi.Depends(get_offices_service),
]
