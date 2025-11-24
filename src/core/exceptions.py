"""Обработчики исключений"""

from fastapi import HTTPException, Request, status
from fastapi.responses import JSONResponse
from fastapi.exceptions import RequestValidationError
from sqlalchemy.exc import SQLAlchemyError, IntegrityError, DatabaseError


class NotFoundError(HTTPException):
    """Ошибка 404"""

    def __init__(self, detail: str = "Ресурс не найден"):
        super().__init__(status_code=status.HTTP_404_NOT_FOUND, detail=detail)


class BadRequestError(HTTPException):
    """Ошибка 400"""

    def __init__(self, detail: str = "Неверный запрос"):
        super().__init__(status_code=status.HTTP_400_BAD_REQUEST, detail=detail)


class InsufficientStockError(BadRequestError):
    """Ошибка недостаточного количества товара"""

    def __init__(self, detail: str = "Недостаточно товара на складе"):
        super().__init__(detail=detail)


class DatabaseOperationError(BadRequestError):
    """Ошибка операции с базой данных"""

    def __init__(self, detail: str = "Ошибка при выполнении операции с базой данных"):
        super().__init__(detail=detail)


async def http_exception_handler(request: Request, exc: HTTPException) -> JSONResponse:
    """Обработчик HTTP исключений"""
    return JSONResponse(
        status_code=exc.status_code,
        content={
            "success": False,
            "message": exc.detail,
            "data": None,
        },
    )


async def validation_exception_handler(
    request: Request, exc: RequestValidationError
) -> JSONResponse:
    """Обработчик ошибок валидации запросов"""
    # Формируем понятное сообщение об ошибке
    errors = exc.errors()
    error_messages = []

    for error in errors:
        # Получаем путь к полю (исключаем "body" из пути для более читаемого сообщения)
        loc = [str(loc) for loc in error.get("loc", []) if loc != "body"]
        field = " -> ".join(loc) if loc else "тело запроса"
        error_type = error.get("type", "validation_error")
        error_msg = error.get("msg", "Ошибка валидации")

        # Форматируем сообщение для пользователя
        if error_type == "greater_than":
            error_messages.append(f"Поле '{field}': значение должно быть больше 0")
        elif error_type == "less_than":
            error_messages.append(
                f"Поле '{field}': значение должно быть меньше указанного"
            )
        elif error_type == "missing":
            error_messages.append(f"Поле '{field}': обязательное поле отсутствует")
        elif error_type == "value_error":
            error_messages.append(f"Поле '{field}': неверное значение")
        else:
            # Используем оригинальное сообщение, если оно понятное
            error_messages.append(f"Поле '{field}': {error_msg}")

    message = "; ".join(error_messages) if error_messages else "Ошибка валидации данных"

    return JSONResponse(
        status_code=status.HTTP_400_BAD_REQUEST,
        content={
            "success": False,
            "message": message,
            "data": None,
        },
    )


async def database_exception_handler(
    request: Request, exc: SQLAlchemyError
) -> JSONResponse:
    """Обработчик ошибок базы данных"""
    # Определяем тип ошибки и формируем понятное сообщение
    if isinstance(exc, IntegrityError):
        # Ошибки целостности данных (уникальные ключи, внешние ключи и т.д.)
        error_detail = str(exc.orig) if hasattr(exc, "orig") else str(exc)

        # Пытаемся извлечь более понятное сообщение
        if (
            "unique constraint" in error_detail.lower()
            or "duplicate key" in error_detail.lower()
        ):
            message = (
                "Нарушение уникальности данных. Запись с такими данными уже существует"
            )
        elif "foreign key constraint" in error_detail.lower():
            message = "Нарушение ссылочной целостности. Связанная запись не найдена"
        elif "not null constraint" in error_detail.lower():
            message = "Обязательное поле не может быть пустым"
        else:
            message = "Ошибка целостности данных"
    elif isinstance(exc, DatabaseError):
        # Общие ошибки базы данных
        message = "Ошибка при работе с базой данных"
    else:
        # Другие ошибки SQLAlchemy
        message = "Ошибка при выполнении операции с базой данных"

    return JSONResponse(
        status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
        content={
            "success": False,
            "message": message,
            "data": None,
        },
    )
