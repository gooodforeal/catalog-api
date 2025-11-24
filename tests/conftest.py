"""Конфигурация и фикстуры для тестов"""

import pytest
from httpx import AsyncClient
from fastapi import FastAPI
from sqlalchemy.ext.asyncio import (
    AsyncSession,
    async_sessionmaker,
    create_async_engine,
)
from sqlalchemy.pool import StaticPool

from src.core.database import Base, get_db
from src.core.config import settings
from src.core.middleware import setup_cors
from src.core.exceptions import (
    http_exception_handler,
    validation_exception_handler,
    database_exception_handler,
)
from fastapi import HTTPException
from fastapi.exceptions import RequestValidationError
from sqlalchemy.exc import SQLAlchemyError
from src.api import base
from src.api.v1 import router as v1_router
from src.domains.categories.model import Category
from src.domains.clients.model import Client
from src.domains.nomenclature.model import Nomenclature
from src.domains.orders.model import Order


# Тестовая база данных в памяти
TEST_DATABASE_URL = "sqlite+aiosqlite:///:memory:"


@pytest.fixture(scope="function")
async def test_engine():
    """Создает тестовый движок БД"""
    engine = create_async_engine(
        TEST_DATABASE_URL,
        connect_args={"check_same_thread": False},
        poolclass=StaticPool,
        echo=False,
    )
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)

    yield engine

    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.drop_all)
    await engine.dispose()


@pytest.fixture(scope="function")
async def test_session(test_engine):
    """Создает тестовую сессию БД"""
    async_session_maker = async_sessionmaker(
        test_engine,
        class_=AsyncSession,
        expire_on_commit=False,
    )
    async with async_session_maker() as session:
        yield session


@pytest.fixture(scope="function")
def test_app():
    """Создает тестовое приложение FastAPI"""
    test_app = FastAPI(
        title=settings.project_name,
        version=settings.project_version,
    )

    # Настройка CORS
    setup_cors(test_app)

    # Обработчики исключений
    test_app.add_exception_handler(HTTPException, http_exception_handler)
    test_app.add_exception_handler(RequestValidationError, validation_exception_handler)
    test_app.add_exception_handler(SQLAlchemyError, database_exception_handler)

    # Подключение роутеров
    test_app.include_router(base.router)
    test_app.include_router(v1_router, prefix="/api/v1")

    return test_app


@pytest.fixture(scope="function")
async def client(test_session: AsyncSession, test_app: FastAPI):
    """Создает тестовый HTTP клиент"""

    async def override_get_db():
        yield test_session

    test_app.dependency_overrides[get_db] = override_get_db

    async with AsyncClient(app=test_app, base_url="http://test") as ac:
        yield ac

    test_app.dependency_overrides.clear()


@pytest.fixture
async def test_client(test_session: AsyncSession):
    """Создает тестового клиента"""
    client = Client(name="Тестовый клиент", address="Тестовый адрес")
    test_session.add(client)
    await test_session.commit()
    await test_session.refresh(client)
    return client


@pytest.fixture
async def test_category(test_session: AsyncSession):
    """Создает тестовую категорию"""
    category = Category(name="Тестовая категория")
    test_session.add(category)
    await test_session.commit()
    await test_session.refresh(category)
    return category


@pytest.fixture
async def test_nomenclature(test_session: AsyncSession, test_category: Category):
    """Создает тестовую номенклатуру"""
    from decimal import Decimal

    nomenclature = Nomenclature(
        name="Тестовый товар",
        quantity=100,
        price=Decimal("1000.00"),
        category_id=test_category.id,
    )
    test_session.add(nomenclature)
    await test_session.commit()
    await test_session.refresh(nomenclature)
    return nomenclature


@pytest.fixture
async def test_order(test_session: AsyncSession, test_client: Client):
    """Создает тестовый заказ"""
    order = Order(client_id=test_client.id)
    test_session.add(order)
    await test_session.commit()
    await test_session.refresh(order)
    return order
