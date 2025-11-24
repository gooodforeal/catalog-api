"""Базовый роутер API"""

from fastapi import APIRouter

router = APIRouter()


@router.get("/")
async def root() -> dict[str, str]:
    """Корневой эндпоинт"""
    return {"message": "Catalog API"}


@router.get("/health")
async def health() -> dict[str, str]:
    """Проверка здоровья приложения"""
    return {"status": "ok"}
