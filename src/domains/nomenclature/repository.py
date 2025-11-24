"""Репозиторий для номенклатуры"""

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from src.core.base_repository import BaseRepository
from src.domains.nomenclature.model import Nomenclature


class NomenclatureRepository(BaseRepository[Nomenclature]):
    """Репозиторий для работы с номенклатурой"""

    def __init__(self, session: AsyncSession):
        super().__init__(session, Nomenclature)

    async def get_by_id_for_update(self, id: int) -> Nomenclature | None:
        """Получить запись по ID с блокировкой FOR UPDATE (для транзакций)"""
        result = await self.session.execute(
            select(Nomenclature).where(Nomenclature.id == id).with_for_update()
        )
        return result.scalar_one_or_none()

    async def get_by_category_id(self, category_id: int) -> list[Nomenclature]:
        """Получить номенклатуру по категории"""
        result = await self.session.execute(
            select(Nomenclature).where(Nomenclature.category_id == category_id)
        )
        return list(result.scalars().all())

    async def check_stock(self, nomenclature_id: int, required_quantity: int) -> bool:
        """Проверить наличие товара на складе"""
        nomenclature = await self.get_by_id(nomenclature_id)
        if not nomenclature:
            return False
        return nomenclature.quantity >= required_quantity
