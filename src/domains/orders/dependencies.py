"""Зависимости для заказов"""

from fastapi import Depends
from sqlalchemy.ext.asyncio import AsyncSession

from src.core.database import get_db
from src.domains.nomenclature.repository import NomenclatureRepository
from src.domains.orders.repository import OrderItemRepository, OrderRepository
from src.domains.orders.service import OrderService


def get_order_service(
    session: AsyncSession = Depends(get_db),
) -> OrderService:
    """Получить сервис заказов"""
    order_repository = OrderRepository(session)
    order_item_repository = OrderItemRepository(session)
    nomenclature_repository = NomenclatureRepository(session)
    return OrderService(
        order_repository=order_repository,
        order_item_repository=order_item_repository,
        nomenclature_repository=nomenclature_repository,
    )
