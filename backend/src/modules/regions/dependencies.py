from typing import Annotated  # noqa: CPY001

import fastapi
from backend.src.core.dependencies import SessionDep
from backend.src.modules.regions.service import RegionsService


async def get_regions_service(
    session: SessionDep,
) -> RegionsService:
    return RegionsService(session)


RegionsServiceDep = Annotated[
    RegionsService, fastapi.Depends(get_regions_service),
]
