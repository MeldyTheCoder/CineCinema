# noqa: CPY001
import fastapi

# from backend.src.modules.users.dependencies import CurrentUserDep

router = fastapi.APIRouter(
    prefix="/payments",
    tags=["Платежи"],
)


# @router.post("/{payment_id}/", name="Оплата заказа")
# async def pay_order(user: CurrentUserDep, payment_id: int):  # noqa: ANN201
#     payment = await models.Payment.objects.get_or_none(id=payment_id)
#     if not payment:
#         raise fastapi.HTTPException(
#             detail="Платеж не найден.",
#             status_code=404,
#         )

#     success_url = await models.pay_order(payment, user)
#     return {"redirect_url": success_url}
