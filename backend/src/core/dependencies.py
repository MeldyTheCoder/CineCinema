from typing import Annotated  # noqa: CPY001

import fastapi
from sqlalchemy.ext.asyncio import AsyncSession

from backend.src.core.database import get_session

SessionDep = Annotated[AsyncSession, fastapi.Depends(get_session)]
