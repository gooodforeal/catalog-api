"""Репозиторий для категорий"""

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from src.core.base_repository import BaseRepository
from src.domains.categories.model import Category


class CategoryRepository(BaseRepository[Category]):
    """Репозиторий для работы с категориями"""

    def __init__(self, session: AsyncSession):
        super().__init__(session, Category)

    async def get_by_parent_id(self, parent_id: int | None) -> list[Category]:
        """Получить категории по parent_id"""
        result = await self.session.execute(
            select(Category).where(Category.parent_id == parent_id)
        )
        return list(result.scalars().all())

    async def count_children(self, category_id: int) -> int:
        """Подсчитать количество дочерних элементов первого уровня"""
        result = await self.session.execute(
            select(Category).where(Category.parent_id == category_id)
        )
        return len(list(result.scalars().all()))
