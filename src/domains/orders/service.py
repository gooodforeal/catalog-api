"""Сервис для работы с заказами"""

from sqlalchemy.exc import SQLAlchemyError, IntegrityError

from src.core.exceptions import (
    DatabaseOperationError,
    InsufficientStockError,
    NotFoundError,
)
from src.domains.nomenclature.repository import NomenclatureRepository
from src.domains.orders.repository import OrderItemRepository, OrderRepository
from src.domains.orders.schemas import AddItemToOrderResponse


class OrderService:
    """Сервис для бизнес-логики заказов"""

    def __init__(
        self,
        order_repository: OrderRepository,
        order_item_repository: OrderItemRepository,
        nomenclature_repository: NomenclatureRepository,
    ):
        self.order_repository = order_repository
        self.order_item_repository = order_item_repository
        self.nomenclature_repository = nomenclature_repository

    async def add_item_to_order(
        self,
        order_id: int,
        nomenclature_id: int,
        quantity: int,
    ) -> AddItemToOrderResponse:
        """
        Добавить товар в заказ.
        Если товар уже есть в заказе, увеличивает количество.
        Если товара нет в наличии, выбрасывает исключение.

        Вся операция выполняется в единой транзакции с блокировкой FOR UPDATE
        для предотвращения race conditions.
        """
        try:
            # Проверяем существование заказа
            order = await self.order_repository.get_by_id(order_id)
            if not order:
                raise NotFoundError(f"Заказ с ID {order_id} не найден")

            # Получаем номенклатуру с блокировкой FOR UPDATE для предотвращения race condition
            nomenclature = await self.nomenclature_repository.get_by_id_for_update(
                nomenclature_id
            )
            if not nomenclature:
                raise NotFoundError(f"Номенклатура с ID {nomenclature_id} не найдена")

            # Ищем существующую позицию в заказе
            existing_item = (
                await self.order_repository.get_order_items_by_order_and_nomenclature(
                    order_id,
                    nomenclature_id,
                )
            )

            # Проверяем наличие товара на складе (блокировка уже установлена)
            current_stock = nomenclature.quantity

            # Проверяем достаточность товара на складе
            if current_stock < quantity:
                raise InsufficientStockError(
                    f"Недостаточно товара на складе. Доступно: {current_stock}, требуется: {quantity}"
                )

            # Все операции выполняются в одной транзакции без отдельных commit
            if existing_item:
                # Если товар уже есть в заказе, увеличиваем количество существующей позиции
                new_total_quantity = existing_item.quantity + quantity
                await self.order_item_repository.update_without_commit(
                    existing_item,
                    quantity=new_total_quantity,
                )
                total_quantity = new_total_quantity
                message = f"Количество товара в заказе увеличено до {total_quantity}"
            else:
                # Если товара нет в заказе, создаем новую позицию
                await self.order_item_repository.create_without_commit(
                    order_id=order_id,
                    nomenclature_id=nomenclature_id,
                    quantity=quantity,
                    price=nomenclature.price,
                )
                total_quantity = quantity
                message = f"Товар добавлен в заказ в количестве {quantity}"

            # Уменьшаем остаток на складе на добавляемое количество
            # Проверка на отрицательный остаток уже выполнена выше
            new_stock = current_stock - quantity
            await self.nomenclature_repository.update_without_commit(
                nomenclature,
                quantity=new_stock,
            )

            # Коммитим всю транзакцию одним запросом
            await self.order_repository.session.commit()

            return AddItemToOrderResponse(
                order_id=order_id,
                nomenclature_id=nomenclature_id,
                quantity=quantity,
                total_quantity=total_quantity,
                message=message,
            )
        except (NotFoundError, InsufficientStockError):
            await self.order_repository.session.rollback()
            raise
        except IntegrityError as e:
            await self.order_repository.session.rollback()
            raise DatabaseOperationError("Ошибка целостности данных") from e
        except SQLAlchemyError as e:
            await self.order_repository.session.rollback()
            raise DatabaseOperationError("Ошибка при работе с базой данных") from e
