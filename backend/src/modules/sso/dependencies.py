from typing import Annotated  # noqa: CPY001

import fastapi
from backend.src.core.dependencies import SessionDep
from backend.src.modules.sso.service import SsoService
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer

bearer_scheme = HTTPBearer(
    scheme_name="JWT",
    description="JWT access токен, полученный через SMS-аутентификацию.",
)

async def get_sso_service(
    session: SessionDep,
) -> SsoService:
    return SsoService(session)


SsoServiceDep = Annotated[SsoService, fastapi.Depends(get_sso_service)]
SsoTokenDep = Annotated[HTTPAuthorizationCredentials, fastapi.Depends(bearer_scheme)]
