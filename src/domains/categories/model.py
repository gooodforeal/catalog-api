"""Модель категории номенклатуры"""

from typing import TYPE_CHECKING

from sqlalchemy import ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship

from src.core.base_model import BaseModel

if TYPE_CHECKING:
    from src.domains.nomenclature.model import Nomenclature


class Category(BaseModel):
    """Модель категории с поддержкой неограниченной вложенности"""

    __tablename__ = "categories"

    name: Mapped[str] = mapped_column(nullable=False)
    parent_id: Mapped[int | None] = mapped_column(
        ForeignKey("categories.id", ondelete="CASCADE"),
        nullable=True,
    )

    # Связи
    parent: Mapped["Category | None"] = relationship(
        "src.domains.categories.model.Category",
        remote_side="src.domains.categories.model.Category.id",
        back_populates="children",
    )
    children: Mapped[list["Category"]] = relationship(
        "src.domains.categories.model.Category",
        back_populates="parent",
        cascade="all, delete-orphan",
    )
    nomenclature_items: Mapped[list["Nomenclature"]] = relationship(
        "src.domains.nomenclature.model.Nomenclature",
        back_populates="category",
    )
