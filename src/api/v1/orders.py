"""Роутеры для заказов"""

from fastapi import APIRouter, Depends, status

from src.core.schemas import StandardResponse
from src.domains.orders.dependencies import get_order_service
from src.domains.orders.schemas import AddItemToOrderRequest, AddItemToOrderResponse
from src.domains.orders.service import OrderService

router = APIRouter()


@router.post(
    "/",
    response_model=StandardResponse[AddItemToOrderResponse],
    status_code=status.HTTP_200_OK,
)
async def add_item_to_order(
    request: AddItemToOrderRequest,
    service: OrderService = Depends(get_order_service),
) -> StandardResponse[AddItemToOrderResponse]:
    """
    Добавить товар в заказ.

    - Если товар уже есть в заказе, его количество увеличивается
    - Если товара нет в наличии, возвращается ошибка
    """
    result = await service.add_item_to_order(
        order_id=request.order_id,
        nomenclature_id=request.nomenclature_id,
        quantity=request.quantity,
    )
    return StandardResponse(
        success=True,
        data=result,
        message=result.message,
    )
