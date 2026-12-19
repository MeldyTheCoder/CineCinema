# noqa: CPY001
import typing

import fastapi
from backend.src.modules.orders.dependencies import OrdersServiceDep
from backend.src.modules.orders.dto import (
    AddLocalOrderRequestDto,
    CreateOrderRequestDto,
    OrderResponseDto,
    OrdersListResponseDto,
    UserOrdersRequestDto,
)
from backend.src.modules.users.dependencies import CurrentUserDep

router = fastapi.APIRouter(
    prefix="/orders",
    tags=["Заказы"],
)


@router.post("/create/", name="Создание заказа")
async def create_order(
    user: CurrentUserDep,
    form_data: CreateOrderRequestDto,
    service: OrdersServiceDep,
) -> OrderResponseDto:
    return await service.create_order(
        schedule_id=form_data.schedule,
        seats_ids=form_data.seats,
        user_id=user.id,
        payment_method=form_data.payment_data.payment_method,
    )


@router.get("/", name="Вывод всех заказов авторизованного пользователя")
async def get_user_orders(
    user: CurrentUserDep,
    data: typing.Annotated[UserOrdersRequestDto, fastapi.Query()],
    service: OrdersServiceDep,
) -> OrdersListResponseDto:
    return await service.get_user_orders(
        user_id=user.id,
        page=data.page,
        search=data.search,
        status=data.status,
    )


@router.post("/add/", name="Добавление заказа из чека")
async def add_local_order(
    user: CurrentUserDep,
    form_data: AddLocalOrderRequestDto,
    service: OrdersServiceDep,
) -> OrderResponseDto:
    return await service.add_user_local_order(
        user=user,
        order_id=form_data.order_id,
        price=form_data.price,
    )


@router.post("/{order_id}/cancel/", name="Отмена заказа")
async def cancel_order(
    user: CurrentUserDep,
    order_id: int,
    service: OrdersServiceDep,
) -> OrderResponseDto:
    return await service.cancel_order(user_id=user.id, order_id=order_id)


@router.post("/{order_id}/refund/", name="Возврат заказа")
async def refund_order(
    user: CurrentUserDep,
    order_id: int,
    service: OrdersServiceDep,
) -> OrderResponseDto:
    return await service.refund_order(order_id=order_id, user_id=user.id)
