"""API версии 1"""

from fastapi import APIRouter

from src.api.v1 import orders

router = APIRouter()

router.include_router(orders.router, prefix="/orders", tags=["orders"])
