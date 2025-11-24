"""Общие Pydantic схемы"""

from typing import Generic, TypeVar

from pydantic import BaseModel

T = TypeVar("T")


class StandardResponse(BaseModel, Generic[T]):
    """Стандартный ответ API"""

    success: bool = True
    data: T | None = None
    message: str | None = None
