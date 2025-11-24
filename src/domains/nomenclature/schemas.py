"""Pydantic схемы для номенклатуры"""

from datetime import datetime
from decimal import Decimal

from pydantic import BaseModel, ConfigDict


class NomenclatureBase(BaseModel):
    """Базовая схема номенклатуры"""

    name: str
    quantity: int
    price: Decimal
    category_id: int | None = None


class NomenclatureCreate(NomenclatureBase):
    """Схема создания номенклатуры"""

    pass


class NomenclatureUpdate(BaseModel):
    """Схема обновления номенклатуры"""

    name: str | None = None
    quantity: int | None = None
    price: Decimal | None = None
    category_id: int | None = None


class NomenclatureResponse(NomenclatureBase):
    """Схема ответа номенклатуры"""

    id: int
    created_at: datetime
    updated_at: datetime

    model_config = ConfigDict(from_attributes=True)
