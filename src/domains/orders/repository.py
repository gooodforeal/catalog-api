"""Репозиторий для заказов"""

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from src.core.base_repository import BaseRepository
from src.domains.orders.model import Order, OrderItem


class OrderRepository(BaseRepository[Order]):
    """Репозиторий для работы с заказами"""

    def __init__(self, session: AsyncSession):
        super().__init__(session, Order)

    async def get_order_items_by_order_and_nomenclature(
        self,
        order_id: int,
        nomenclature_id: int,
    ) -> OrderItem | None:
        """Получить позицию заказа по заказу и номенклатуре"""
        result = await self.session.execute(
            select(OrderItem).where(
                OrderItem.order_id == order_id,
                OrderItem.nomenclature_id == nomenclature_id,
            )
        )
        return result.scalar_one_or_none()


class OrderItemRepository(BaseRepository[OrderItem]):
    """Репозиторий для работы с позициями заказов"""

    def __init__(self, session: AsyncSession):
        super().__init__(session, OrderItem)
