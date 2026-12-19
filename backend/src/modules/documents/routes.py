# noqa: CPY001
import fastapi
from backend.src.modules.documents.dependencies import DocumentsServiceDep
from backend.src.modules.users.dependencies import CurrentUserDep

router = fastapi.APIRouter(
    prefix="/documents",
    tags=["Документы"],
)

@router.get("/{order_id}/ticket/", name="Печать билета на фильм")
async def download_order_ticket(
    user: CurrentUserDep,
    order_id: int,
    service: DocumentsServiceDep,
) -> fastapi.Response:
    template = await service.generate_ticket(order_id, user.id)
    return fastapi.Response(
        content=template,
        media_type="text/html",
        headers={"Content-Disposition": "attachment; filename=ticket.html"},
    )


@router.get("/{order_id}/receipt/", name="Печать чека заказа")
async def download_order_receipt(
    user: CurrentUserDep,
    order_id: int,
    service: DocumentsServiceDep,
) -> fastapi.Response:
    template = await service.generate_receipt(order_id, user.id)
    return fastapi.Response(
        content=template,
        media_type="text/html",
        headers={
            "Content-Disposition": "attachment; filename=receipt.html",
        },
    )
