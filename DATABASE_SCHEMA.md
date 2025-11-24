# Схема базы данных

## Описание

База данных для системы управления каталогом товаров с поддержкой заказов, клиентов и иерархических категорий.

## Сущности

### 1. Categories (Категории)

Таблица для хранения иерархической структуры категорий товаров с неограниченным уровнем вложенности.

**Поля:**
- `id` (INTEGER, PRIMARY KEY) - Уникальный идентификатор категории
- `name` (VARCHAR, NOT NULL) - Наименование категории
- `parent_id` (INTEGER, NULLABLE, FK -> categories.id) - Ссылка на родительскую категорию
- `created_at` (TIMESTAMP WITH TIME ZONE, NOT NULL) - Дата создания
- `updated_at` (TIMESTAMP WITH TIME ZONE, NOT NULL) - Дата обновления

**Индексы:**
- `ix_categories_parent_id` - Индекс для быстрого поиска дочерних категорий

**Особенности:**
- Использует рекурсивную связь (self-referencing) для поддержки неограниченной вложенности
- При удалении родительской категории дочерние удаляются каскадно (CASCADE)

### 2. Nomenclature (Номенклатура)

Таблица для хранения информации о товарах.

**Поля:**
- `id` (INTEGER, PRIMARY KEY) - Уникальный идентификатор товара
- `name` (VARCHAR, NOT NULL) - Наименование товара
- `quantity` (INTEGER, NOT NULL) - Количество товара на складе
- `price` (NUMERIC(10, 2), NOT NULL) - Цена товара
- `category_id` (INTEGER, NULLABLE, FK -> categories.id) - Ссылка на категорию
- `created_at` (TIMESTAMP WITH TIME ZONE, NOT NULL) - Дата создания
- `updated_at` (TIMESTAMP WITH TIME ZONE, NOT NULL) - Дата обновления

**Индексы:**
- `ix_nomenclature_category_id` - Индекс для фильтрации по категориям

**Особенности:**
- При удалении категории связь с товаром обнуляется (SET NULL)
- Поле `quantity` используется для контроля остатков на складе

### 3. Clients (Клиенты)

Таблица для хранения информации о клиентах.

**Поля:**
- `id` (INTEGER, PRIMARY KEY) - Уникальный идентификатор клиента
- `name` (VARCHAR, NOT NULL) - Наименование клиента
- `address` (VARCHAR, NOT NULL) - Адрес клиента
- `created_at` (TIMESTAMP WITH TIME ZONE, NOT NULL) - Дата создания
- `updated_at` (TIMESTAMP WITH TIME ZONE, NOT NULL) - Дата обновления

### 4. Orders (Заказы)

Таблица для хранения заказов клиентов.

**Поля:**
- `id` (INTEGER, PRIMARY KEY) - Уникальный идентификатор заказа
- `client_id` (INTEGER, NOT NULL, FK -> clients.id) - Ссылка на клиента
- `created_at` (TIMESTAMP WITH TIME ZONE, NOT NULL) - Дата создания заказа
- `updated_at` (TIMESTAMP WITH TIME ZONE, NOT NULL) - Дата обновления

**Индексы:**
- `ix_orders_client_id` - Индекс для поиска заказов клиента
- `ix_orders_created_at` - Индекс для фильтрации по дате (используется в отчетах)

**Особенности:**
- При удалении клиента все его заказы удаляются каскадно (CASCADE)

### 5. OrderItems (Позиции заказа)

Таблица для хранения позиций в заказах (связь многие-ко-многим между заказами и товарами).

**Поля:**
- `id` (INTEGER, PRIMARY KEY) - Уникальный идентификатор позиции
- `order_id` (INTEGER, NOT NULL, FK -> orders.id) - Ссылка на заказ
- `nomenclature_id` (INTEGER, NOT NULL, FK -> nomenclature.id) - Ссылка на товар
- `quantity` (INTEGER, NOT NULL) - Количество товара в заказе
- `price` (NUMERIC(10, 2), NOT NULL) - Цена товара на момент заказа (snapshot)
- `created_at` (TIMESTAMP WITH TIME ZONE, NOT NULL) - Дата создания
- `updated_at` (TIMESTAMP WITH TIME ZONE, NOT NULL) - Дата обновления

**Индексы:**
- `ix_order_items_order_id` - Индекс для поиска позиций заказа
- `ix_order_items_nomenclature_id` - Индекс для поиска заказов по товару
- `ix_order_items_order_nomenclature` - Составной индекс для оптимизации запросов

**Особенности:**
- Поле `price` хранит цену на момент создания заказа (историческая цена)
- При удалении заказа или товара позиции удаляются каскадно (CASCADE)
- Одна позиция может быть обновлена для увеличения количества товара

## Диаграмма связей

```
Categories (self-referencing)
    │
    ├── parent_id -> Categories.id
    │
    └── Nomenclature.category_id -> Categories.id

Clients
    │
    └── Orders.client_id -> Clients.id

Orders
    │
    └── OrderItems.order_id -> Orders.id

Nomenclature
    │
    └── OrderItems.nomenclature_id -> Nomenclature.id
```

## Примеры использования

### Создание дерева категорий

```sql
-- Категория первого уровня
INSERT INTO categories (name, parent_id) VALUES ('Электроника', NULL);

-- Подкатегория
INSERT INTO categories (name, parent_id) 
VALUES ('Смартфоны', (SELECT id FROM categories WHERE name = 'Электроника'));

-- Подкатегория третьего уровня
INSERT INTO categories (name, parent_id) 
VALUES ('Apple', (SELECT id FROM categories WHERE name = 'Смартфоны'));
```

### Добавление товара

```sql
INSERT INTO nomenclature (name, quantity, price, category_id)
VALUES ('iPhone 15', 10, 79999.00, 
    (SELECT id FROM categories WHERE name = 'Apple'));
```

### Создание заказа

```sql
-- Создание заказа
INSERT INTO orders (client_id) 
VALUES ((SELECT id FROM clients WHERE name = 'Иван Иванов'));

-- Добавление товара в заказ
INSERT INTO order_items (order_id, nomenclature_id, quantity, price)
VALUES (
    (SELECT id FROM orders ORDER BY created_at DESC LIMIT 1),
    (SELECT id FROM nomenclature WHERE name = 'iPhone 15'),
    2,
    (SELECT price FROM nomenclature WHERE name = 'iPhone 15')
);
```

## Оптимизация

Для повышения производительности рекомендуется:

1. **Индексы** - уже созданы для основных связей и полей фильтрации
2. **Материализованные представления** - для часто запрашиваемых отчетов (см. sql_queries.sql)
3. **Партиционирование** - для таблицы orders по дате создания (при больших объемах данных)
4. **Денормализация** - добавление поля root_category_id в nomenclature для быстрого доступа к категории первого уровня

