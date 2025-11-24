"""Pydantic схемы для клиентов"""

from datetime import datetime

from pydantic import BaseModel, ConfigDict


class ClientBase(BaseModel):
    """Базовая схема клиента"""

    name: str
    address: str


class ClientCreate(ClientBase):
    """Схема создания клиента"""

    pass


class ClientUpdate(BaseModel):
    """Схема обновления клиента"""

    name: str | None = None
    address: str | None = None


class ClientResponse(ClientBase):
    """Схема ответа клиента"""

    id: int
    created_at: datetime
    updated_at: datetime

    model_config = ConfigDict(from_attributes=True)


class ClientTotalResponse(BaseModel):
    """Схема ответа с суммой заказов клиента"""

    client_name: str
    total_amount: float
