"""Модель клиента"""

from typing import TYPE_CHECKING

from sqlalchemy.orm import Mapped, mapped_column, relationship

from src.core.base_model import BaseModel

if TYPE_CHECKING:
    from src.domains.orders.model import Order


class Client(BaseModel):
    """Модель клиента"""

    __tablename__ = "clients"

    name: Mapped[str] = mapped_column(nullable=False)
    address: Mapped[str] = mapped_column(nullable=False)

    # Связи
    orders: Mapped[list["Order"]] = relationship(
        "src.domains.orders.model.Order",
        back_populates="client",
        cascade="all, delete-orphan",
    )
