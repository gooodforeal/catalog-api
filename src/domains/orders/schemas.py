"""Pydantic схемы для заказов"""

from datetime import datetime
from decimal import Decimal

from pydantic import BaseModel, ConfigDict, Field


class OrderItemBase(BaseModel):
    """Базовая схема позиции заказа"""

    nomenclature_id: int
    quantity: int
    price: Decimal


class OrderItemCreate(OrderItemBase):
    """Схема создания позиции заказа"""

    pass


class OrderItemResponse(OrderItemBase):
    """Схема ответа позиции заказа"""

    id: int
    order_id: int
    created_at: datetime
    updated_at: datetime

    model_config = ConfigDict(from_attributes=True)


class OrderBase(BaseModel):
    """Базовая схема заказа"""

    client_id: int


class OrderCreate(OrderBase):
    """Схема создания заказа"""

    pass


class OrderResponse(OrderBase):
    """Схема ответа заказа"""

    id: int
    created_at: datetime
    updated_at: datetime

    model_config = ConfigDict(from_attributes=True)


class AddItemToOrderRequest(BaseModel):
    """Схема запроса добавления товара в заказ"""

    order_id: int
    nomenclature_id: int
    quantity: int = Field(gt=0, description="Количество должно быть больше нуля")


class AddItemToOrderResponse(BaseModel):
    """Схема ответа добавления товара в заказ"""

    order_id: int
    nomenclature_id: int
    quantity: int
    total_quantity: int
    message: str
