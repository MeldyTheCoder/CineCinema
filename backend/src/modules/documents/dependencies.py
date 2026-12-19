# noqa: CPY001
from typing import Annotated

import fastapi
from backend.src.core.dependencies import SessionDep
from backend.src.modules.documents.service import DocumentsService


async def get_documents_service(
    session: SessionDep,
) -> DocumentsService:
    return DocumentsService(session)


DocumentsServiceDep = Annotated[
    DocumentsService, fastapi.Depends(get_documents_service),
]
