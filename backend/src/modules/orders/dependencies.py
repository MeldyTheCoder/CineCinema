from typing import Annotated  # noqa: CPY001

import fastapi
from backend.src.core.dependencies import SessionDep
from backend.src.modules.orders.service import OrdersService


async def get_orders_service(
    session: SessionDep,
) -> OrdersService:
    return OrdersService(session)


OrdersServiceDep = Annotated[
    OrdersService, fastapi.Depends(get_orders_service),
]
