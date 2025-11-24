"""Точка входа приложения"""

from fastapi import FastAPI

from src.api import base
from src.api.v1 import router as v1_router
from src.core.config import settings
from fastapi import HTTPException
from fastapi.exceptions import RequestValidationError
from sqlalchemy.exc import SQLAlchemyError
from src.core.exceptions import (
    http_exception_handler,
    validation_exception_handler,
    database_exception_handler,
)
from src.core.lifespan import lifespan
from src.core.middleware import setup_cors

# Импорт всех моделей для регистрации в SQLAlchemy
from src.domains.categories.model import Category  # noqa: F401
from src.domains.clients.model import Client  # noqa: F401
from src.domains.nomenclature.model import Nomenclature  # noqa: F401
from src.domains.orders.model import Order, OrderItem  # noqa: F401

app = FastAPI(
    title=settings.project_name,
    version=settings.project_version,
    lifespan=lifespan,
)

# Настройка CORS
setup_cors(app)

# Обработчики исключений
app.add_exception_handler(HTTPException, http_exception_handler)
app.add_exception_handler(RequestValidationError, validation_exception_handler)
app.add_exception_handler(SQLAlchemyError, database_exception_handler)

# Подключение роутеров
app.include_router(base.router)
app.include_router(v1_router, prefix="/api/v1")
