"""Репозиторий для клиентов"""

from sqlalchemy.ext.asyncio import AsyncSession

from src.core.base_repository import BaseRepository
from src.domains.clients.model import Client


class ClientRepository(BaseRepository[Client]):
    """Репозиторий для работы с клиентами"""

    def __init__(self, session: AsyncSession):
        super().__init__(session, Client)
