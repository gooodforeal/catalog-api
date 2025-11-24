"""Модели заказов"""

from decimal import Decimal
from typing import TYPE_CHECKING

from sqlalchemy import ForeignKey, Integer, Numeric
from sqlalchemy.orm import Mapped, mapped_column, relationship

from src.core.base_model import BaseModel

if TYPE_CHECKING:
    from src.domains.clients.model import Client
    from src.domains.nomenclature.model import Nomenclature


class Order(BaseModel):
    """Модель заказа"""

    __tablename__ = "orders"

    client_id: Mapped[int] = mapped_column(
        ForeignKey("clients.id", ondelete="CASCADE"),
        nullable=False,
    )

    # Связи
    client: Mapped["Client"] = relationship(
        "src.domains.clients.model.Client",
        back_populates="orders",
    )
    items: Mapped[list["OrderItem"]] = relationship(
        "src.domains.orders.model.OrderItem",
        back_populates="order",
        cascade="all, delete-orphan",
    )


class OrderItem(BaseModel):
    """Модель позиции заказа"""

    __tablename__ = "order_items"

    order_id: Mapped[int] = mapped_column(
        ForeignKey("orders.id", ondelete="CASCADE"),
        nullable=False,
    )
    nomenclature_id: Mapped[int] = mapped_column(
        ForeignKey("nomenclature.id", ondelete="CASCADE"),
        nullable=False,
    )
    quantity: Mapped[int] = mapped_column(Integer, nullable=False)
    price: Mapped[Decimal] = mapped_column(
        Numeric(10, 2),
        nullable=False,
    )

    # Связи
    order: Mapped["Order"] = relationship(
        "src.domains.orders.model.Order",
        back_populates="items",
    )
    nomenclature: Mapped["Nomenclature"] = relationship(
        "src.domains.nomenclature.model.Nomenclature",
        back_populates="order_items",
    )
