"""Тесты для эндпоинта заказов"""

import pytest
from httpx import AsyncClient
from sqlalchemy.ext.asyncio import AsyncSession

from src.domains.orders.model import OrderItem


@pytest.mark.asyncio
async def test_add_item_to_order_success_new_item(
    client: AsyncClient,
    test_order,
    test_nomenclature,
):
    """Тест успешного добавления нового товара в заказ"""
    response = await client.post(
        "/api/v1/orders/",
        json={
            "order_id": test_order.id,
            "nomenclature_id": test_nomenclature.id,
            "quantity": 5,
        },
    )

    assert response.status_code == 200
    data = response.json()
    assert data["success"] is True
    assert data["data"]["order_id"] == test_order.id
    assert data["data"]["nomenclature_id"] == test_nomenclature.id
    assert data["data"]["quantity"] == 5
    assert data["data"]["total_quantity"] == 5
    assert "Товар добавлен в заказ" in data["data"]["message"]


@pytest.mark.asyncio
async def test_add_item_to_order_success_existing_item(
    client: AsyncClient,
    test_session: AsyncSession,
    test_order,
    test_nomenclature,
):
    """Тест успешного увеличения количества существующего товара в заказе"""
    from decimal import Decimal

    # Создаем существующую позицию в заказе
    existing_item = OrderItem(
        order_id=test_order.id,
        nomenclature_id=test_nomenclature.id,
        quantity=3,
        price=Decimal("1000.00"),
    )
    test_session.add(existing_item)
    await test_session.commit()

    # Добавляем еще товар
    response = await client.post(
        "/api/v1/orders/",
        json={
            "order_id": test_order.id,
            "nomenclature_id": test_nomenclature.id,
            "quantity": 2,
        },
    )

    assert response.status_code == 200
    data = response.json()
    assert data["success"] is True
    assert data["data"]["order_id"] == test_order.id
    assert data["data"]["nomenclature_id"] == test_nomenclature.id
    assert data["data"]["quantity"] == 2
    assert data["data"]["total_quantity"] == 5  # 3 + 2
    assert "Количество товара в заказе увеличено" in data["data"]["message"]


@pytest.mark.asyncio
async def test_add_item_to_order_decreases_stock(
    client: AsyncClient,
    test_session: AsyncSession,
    test_order,
    test_nomenclature,
):
    """Тест уменьшения остатка на складе при добавлении товара в заказ"""
    initial_stock = test_nomenclature.quantity

    response = await client.post(
        "/api/v1/orders/",
        json={
            "order_id": test_order.id,
            "nomenclature_id": test_nomenclature.id,
            "quantity": 10,
        },
    )

    assert response.status_code == 200

    # Проверяем, что остаток уменьшился
    await test_session.refresh(test_nomenclature)
    assert test_nomenclature.quantity == initial_stock - 10


@pytest.mark.asyncio
async def test_add_item_to_order_order_not_found(
    client: AsyncClient,
    test_nomenclature,
):
    """Тест ошибки при попытке добавить товар в несуществующий заказ"""
    response = await client.post(
        "/api/v1/orders/",
        json={
            "order_id": 99999,
            "nomenclature_id": test_nomenclature.id,
            "quantity": 5,
        },
    )

    assert response.status_code == 404
    data = response.json()
    assert data["success"] is False
    assert "не найден" in data["message"].lower()


@pytest.mark.asyncio
async def test_add_item_to_order_nomenclature_not_found(
    client: AsyncClient,
    test_order,
):
    """Тест ошибки при попытке добавить несуществующий товар в заказ"""
    response = await client.post(
        "/api/v1/orders/",
        json={
            "order_id": test_order.id,
            "nomenclature_id": 99999,
            "quantity": 5,
        },
    )

    assert response.status_code == 404
    data = response.json()
    assert data["success"] is False
    assert "не найдена" in data["message"].lower()


@pytest.mark.asyncio
async def test_add_item_to_order_insufficient_stock(
    client: AsyncClient,
    test_session: AsyncSession,
    test_order,
    test_nomenclature,
):
    """Тест ошибки при недостаточном количестве товара на складе"""
    # Устанавливаем небольшой остаток
    test_nomenclature.quantity = 5
    await test_session.commit()

    response = await client.post(
        "/api/v1/orders/",
        json={
            "order_id": test_order.id,
            "nomenclature_id": test_nomenclature.id,
            "quantity": 10,  # Больше, чем есть на складе
        },
    )

    assert response.status_code == 400
    data = response.json()
    assert data["success"] is False
    assert "недостаточно" in data["message"].lower()


@pytest.mark.asyncio
async def test_add_item_to_order_validation_error_zero_quantity(
    client: AsyncClient,
    test_order,
    test_nomenclature,
):
    """Тест ошибки валидации при количестве <= 0"""
    response = await client.post(
        "/api/v1/orders/",
        json={
            "order_id": test_order.id,
            "nomenclature_id": test_nomenclature.id,
            "quantity": 0,
        },
    )

    assert response.status_code == 400
    data = response.json()
    assert data["success"] is False
    assert (
        "больше 0" in data["message"].lower()
        or "больше нуля" in data["message"].lower()
    )


@pytest.mark.asyncio
async def test_add_item_to_order_validation_error_negative_quantity(
    client: AsyncClient,
    test_order,
    test_nomenclature,
):
    """Тест ошибки валидации при отрицательном количестве"""
    response = await client.post(
        "/api/v1/orders/",
        json={
            "order_id": test_order.id,
            "nomenclature_id": test_nomenclature.id,
            "quantity": -5,
        },
    )

    assert response.status_code == 400
    data = response.json()
    assert data["success"] is False


@pytest.mark.asyncio
async def test_add_item_to_order_validation_error_missing_fields(
    client: AsyncClient,
):
    """Тест ошибки валидации при отсутствии обязательных полей"""
    response = await client.post(
        "/api/v1/orders/",
        json={
            "order_id": 1,
            # Отсутствует nomenclature_id и quantity
        },
    )

    assert response.status_code == 400
    data = response.json()
    assert data["success"] is False


@pytest.mark.asyncio
async def test_add_item_to_order_multiple_items_stock_check(
    client: AsyncClient,
    test_session: AsyncSession,
    test_order,
    test_nomenclature,
):
    """Тест проверки остатка при добавлении нескольких позиций"""
    initial_stock = test_nomenclature.quantity

    # Добавляем первую позицию
    response1 = await client.post(
        "/api/v1/orders/",
        json={
            "order_id": test_order.id,
            "nomenclature_id": test_nomenclature.id,
            "quantity": 20,
        },
    )
    assert response1.status_code == 200

    # Проверяем остаток после первого добавления
    await test_session.refresh(test_nomenclature)
    assert test_nomenclature.quantity == initial_stock - 20

    # Добавляем вторую позицию (увеличиваем количество существующей)
    response2 = await client.post(
        "/api/v1/orders/",
        json={
            "order_id": test_order.id,
            "nomenclature_id": test_nomenclature.id,
            "quantity": 10,
        },
    )
    assert response2.status_code == 200

    # Проверяем остаток после второго добавления
    await test_session.refresh(test_nomenclature)
    assert test_nomenclature.quantity == initial_stock - 30  # 20 + 10
