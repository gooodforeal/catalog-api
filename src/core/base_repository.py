"""Базовый репозиторий"""

from typing import Any, Generic, TypeVar, Type

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.exc import SQLAlchemyError

from src.core.base_model import BaseModel

ModelType = TypeVar("ModelType", bound=BaseModel)


class BaseRepository(Generic[ModelType]):
    """Базовый репозиторий для работы с БД"""

    def __init__(self, session: AsyncSession, model: Type[ModelType]):
        self.session = session
        self.model = model

    async def get_by_id(self, id: int) -> ModelType | None:
        """Получить запись по ID"""
        result = await self.session.execute(
            select(self.model).where(self.model.id == id)
        )
        return result.scalar_one_or_none()

    async def create(self, **kwargs: dict[str, Any]) -> ModelType:
        """Создать новую запись"""
        try:
            instance = self.model(**kwargs)
            self.session.add(instance)
            await self.session.flush()
            await self.session.refresh(instance)
            await self.session.commit()
            return instance
        except SQLAlchemyError:
            await self.session.rollback()
            raise

    async def create_without_commit(self, **kwargs: dict[str, Any]) -> ModelType:
        """Создать новую запись без commit (для использования в транзакциях)"""
        instance = self.model(**kwargs)
        self.session.add(instance)
        await self.session.flush()
        await self.session.refresh(instance)
        return instance

    async def update(self, instance: ModelType, **kwargs: dict[str, Any]) -> ModelType:
        """Обновить запись"""
        try:
            for key, value in kwargs.items():
                setattr(instance, key, value)
            await self.session.flush()
            await self.session.refresh(instance)
            await self.session.commit()
            return instance
        except SQLAlchemyError:
            await self.session.rollback()
            raise

    async def update_without_commit(
        self, instance: ModelType, **kwargs: dict[str, Any]
    ) -> ModelType:
        """Обновить запись без commit (для использования в транзакциях)"""
        for key, value in kwargs.items():
            setattr(instance, key, value)
        await self.session.flush()
        await self.session.refresh(instance)
        return instance

    async def delete(self, instance: ModelType) -> None:
        """Удалить запись"""
        try:
            await self.session.delete(instance)
            await self.session.flush()
            await self.session.commit()
        except SQLAlchemyError:
            await self.session.rollback()
            raise
