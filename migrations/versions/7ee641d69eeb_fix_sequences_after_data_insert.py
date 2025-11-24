"""fix_sequences_after_data_insert

Revision ID: 7ee641d69eeb
Revises: 6db1966135b4
Create Date: 2025-11-24 14:25:53.908033

"""

from typing import Sequence, Union


# revision identifiers, used by Alembic.
revision: str = "7ee641d69eeb"
down_revision: Union[str, Sequence[str], None] = "6db1966135b4"
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    # Эта миграция больше не нужна, так как триггеры автоматически синхронизируют
    # последовательности после каждого INSERT (см. миграцию 6db1966135b4)
    # Оставляем пустой для обратной совместимости
    pass


def downgrade() -> None:
    """Downgrade schema."""
    # Откат не требуется, так как это просто обновление последовательностей
    pass
