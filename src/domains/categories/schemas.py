"""Pydantic схемы для категорий"""

from datetime import datetime

from pydantic import BaseModel, ConfigDict


class CategoryBase(BaseModel):
    """Базовая схема категории"""

    name: str
    parent_id: int | None = None


class CategoryCreate(CategoryBase):
    """Схема создания категории"""

    pass


class CategoryUpdate(BaseModel):
    """Схема обновления категории"""

    name: str | None = None
    parent_id: int | None = None


class CategoryResponse(CategoryBase):
    """Схема ответа категории"""

    id: int
    created_at: datetime
    updated_at: datetime

    model_config = ConfigDict(from_attributes=True)


class CategoryWithChildrenResponse(CategoryResponse):
    """Схема категории с дочерними элементами"""

    children_count: int = 0
