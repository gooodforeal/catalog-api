"""Модель номенклатуры"""

from decimal import Decimal
from typing import TYPE_CHECKING

from sqlalchemy import ForeignKey, Integer, Numeric
from sqlalchemy.orm import Mapped, mapped_column, relationship

from src.core.base_model import BaseModel

if TYPE_CHECKING:
    from src.domains.categories.model import Category
    from src.domains.orders.model import OrderItem


class Nomenclature(BaseModel):
    """Модель номенклатуры товара"""

    __tablename__ = "nomenclature"

    name: Mapped[str] = mapped_column(nullable=False)
    quantity: Mapped[int] = mapped_column(Integer, nullable=False, default=0)
    price: Mapped[Decimal] = mapped_column(
        Numeric(10, 2),
        nullable=False,
    )
    category_id: Mapped[int | None] = mapped_column(
        ForeignKey("categories.id", ondelete="SET NULL"),
        nullable=True,
    )

    # Связи
    category: Mapped["Category | None"] = relationship(
        "src.domains.categories.model.Category",
        back_populates="nomenclature_items",
    )
    order_items: Mapped[list["OrderItem"]] = relationship(
        "src.domains.orders.model.OrderItem",
        back_populates="nomenclature",
    )
