# Catalog API

REST API для управления каталогом товаров с поддержкой заказов, клиентов и иерархических категорий.

## 📋 Содержание

- [Описание проекта](#описание-проекта)
- [Технологический стек](#технологический-стек)
- [Архитектура проекта](#архитектура-проекта)
- [Структура проекта](#структура-проекта)
- [Схема базы данных](#схема-базы-данных)
- [Установка и запуск](#установка-и-запуск)
- [API Endpoints](#api-endpoints)
- [Тестирование](#тестирование)
- [Миграции базы данных](#миграции-базы-данных)

## 🎯 Описание проекта

Catalog API — это асинхронное REST API приложение для управления каталогом товаров. Система позволяет:

- Управлять иерархической структурой категорий товаров
- Работать с номенклатурой товаров (создание, обновление, контроль остатков)
- Управлять клиентами
- Создавать и обрабатывать заказы с автоматическим контролем остатков на складе
- Отслеживать исторические цены товаров в заказах

### Основные возможности

- ✅ Асинхронная обработка запросов
- ✅ Транзакционная целостность данных
- ✅ Защита от race conditions при работе с остатками
- ✅ Иерархические категории с неограниченным уровнем вложенности
- ✅ Автоматическое управление остатками при создании заказов
- ✅ Сохранение исторических цен товаров в заказах
- ✅ RESTful API с автоматической документацией (Swagger/OpenAPI)
- ✅ CORS поддержка
- ✅ Централизованная обработка ошибок

## 🛠 Технологический стек

### Backend
- **Python 3.12+** — язык программирования
- **FastAPI** — современный веб-фреймворк для создания API
- **SQLAlchemy 2.0** (async) — ORM для работы с базой данных
- **Alembic** — система миграций базы данных
- **Pydantic** — валидация данных и настройки
- **Uvicorn** — ASGI сервер

### База данных
- **PostgreSQL 16** — реляционная база данных
- **asyncpg** — асинхронный драйвер для PostgreSQL

### Инструменты разработки
- **uv** — быстрый менеджер пакетов Python
- **pytest** — фреймворк для тестирования
- **pytest-asyncio** — поддержка асинхронных тестов
- **httpx** — HTTP клиент для тестов
- **ruff** — линтер и форматтер кода

### DevOps
- **Docker** — контейнеризация приложения
- **Docker Compose** — оркестрация контейнеров
- **Alembic** — миграции базы данных

## 🏗 Архитектура проекта

Проект следует принципам **Domain-Driven Design (DDD)** и использует многослойную архитектуру:

```
┌─────────────────────────────────────────┐
│         API Layer (FastAPI)            │
│  ┌──────────────┐  ┌──────────────┐   │
│  │   v1/orders  │  │   base.py    │   │
│  └──────────────┘  └──────────────┘   │
└─────────────────────────────────────────┘
                  │
                  ▼
┌─────────────────────────────────────────┐
│      Service Layer (Business Logic)     │
│  ┌──────────────────────────────────┐   │
│  │    OrderService                  │   │
│  │  - add_item_to_order()           │   │
│  │  - Transaction management        │   │
│  └──────────────────────────────────┘   │
└─────────────────────────────────────────┘
                  │
                  ▼
┌─────────────────────────────────────────┐
│    Repository Layer (Data Access)       │
│  ┌──────────┐  ┌──────────┐           │
│  │  Order   │  │Nomenclature│          │
│  │Repository│  │Repository │           │
│  └──────────┘  └──────────┘           │
└─────────────────────────────────────────┘
                  │
                  ▼
┌─────────────────────────────────────────┐
│      Database Layer (PostgreSQL)        │
└─────────────────────────────────────────┘
```

### Паттерны проектирования

1. **Repository Pattern** — абстракция доступа к данным
2. **Service Layer** — бизнес-логика отделена от доступа к данным
3. **Dependency Injection** — через FastAPI Depends
4. **Transaction Management** — управление транзакциями на уровне сервиса

## 📁 Структура проекта

```
catalog-api/
├── src/                          # Исходный код приложения
│   ├── api/                      # API слой
│   │   ├── base.py              # Базовые роутеры (health, root)
│   │   └── v1/                  # API версии 1
│   │       ├── __init__.py      # Регистрация роутеров v1
│   │       └── orders.py        # Эндпоинты для заказов
│   │
│   ├── core/                     # Ядро приложения
│   │   ├── base_model.py        # Базовая модель SQLAlchemy
│   │   ├── base_repository.py   # Базовый репозиторий
│   │   ├── config.py            # Настройки приложения
│   │   ├── database.py          # Подключение к БД
│   │   ├── exceptions.py        # Кастомные исключения
│   │   ├── lifespan.py          # Управление жизненным циклом
│   │   ├── middleware.py        # Middleware (CORS)
│   │   └── schemas.py           # Базовые схемы ответов
│   │
│   ├── domains/                  # Доменная логика (DDD)
│   │   ├── categories/          # Домен категорий
│   │   │   ├── model.py         # SQLAlchemy модель
│   │   │   ├── repository.py    # Репозиторий
│   │   │   └── schemas.py       # Pydantic схемы
│   │   │
│   │   ├── clients/             # Домен клиентов
│   │   │   ├── model.py
│   │   │   ├── repository.py
│   │   │   └── schemas.py
│   │   │
│   │   ├── nomenclature/        # Домен номенклатуры
│   │   │   ├── model.py
│   │   │   ├── repository.py
│   │   │   └── schemas.py
│   │   │
│   │   └── orders/              # Домен заказов
│   │       ├── dependencies.py  # DI для сервисов
│   │       ├── model.py         # Order, OrderItem модели
│   │       ├── repository.py    # OrderRepository, OrderItemRepository
│   │       ├── schemas.py       # Схемы запросов/ответов
│   │       └── service.py       # OrderService (бизнес-логика)
│   │
│   ├── utils/                    # Утилиты
│   │   └── logger.py            # Настройка логирования
│   │
│   └── main.py                  # Точка входа приложения
│
├── migrations/                   # Миграции Alembic
│   ├── env.py                   # Конфигурация Alembic
│   └── versions/                # Файлы миграций
│       ├── 6db1966135b4_initial.py
│       └── 7ee641d69eeb_fix_sequences_after_data_insert.py
│
├── tests/                        # Тесты
│   ├── conftest.py              # Фикстуры pytest
│   ├── test_orders_endpoint.py  # Тесты API заказов
│   └── README.md                # Документация по тестам
│
├── alembic.ini                   # Конфигурация Alembic
├── docker-compose.yml            # Docker Compose конфигурация
├── Dockerfile                    # Docker образ приложения
├── docker-entrypoint.sh          # Entrypoint скрипт для Docker
├── entrypoint.sh                 # Локальный entrypoint скрипт
├── pyproject.toml                # Конфигурация проекта и зависимости
├── pytest.ini                   # Конфигурация pytest
├── sql_queries.sql              # Примеры SQL запросов
├── DATABASE_SCHEMA.md           # Подробная документация схемы БД
└── README.md                    # Этот файл
```

## 🗄 Схема базы данных

### Диаграмма связей (ER-диаграмма)

```mermaid
erDiagram
    CATEGORIES {
        integer id PK "Первичный ключ"
        varchar name "Наименование категории"
        integer parent_id FK "Родительская категория (self-reference)"
        timestamp created_at "Дата создания"
        timestamp updated_at "Дата обновления"
    }
    
    NOMENCLATURE {
        integer id PK "Первичный ключ"
        varchar name "Наименование товара"
        integer quantity "Количество на складе"
        numeric price "Цена товара (NUMERIC(10,2))"
        integer category_id FK "Ссылка на категорию"
        timestamp created_at "Дата создания"
        timestamp updated_at "Дата обновления"
    }
    
    CLIENTS {
        integer id PK "Первичный ключ"
        varchar name "Наименование клиента"
        varchar address "Адрес клиента"
        timestamp created_at "Дата создания"
        timestamp updated_at "Дата обновления"
    }
    
    ORDERS {
        integer id PK "Первичный ключ"
        integer client_id FK "Ссылка на клиента"
        timestamp created_at "Дата создания заказа"
        timestamp updated_at "Дата обновления"
    }
    
    ORDER_ITEMS {
        integer id PK "Первичный ключ"
        integer order_id FK "Ссылка на заказ"
        integer nomenclature_id FK "Ссылка на товар"
        integer quantity "Количество товара в заказе"
        numeric price "Цена на момент заказа (snapshot)"
        timestamp created_at "Дата создания"
        timestamp updated_at "Дата обновления"
    }

    %% Рекурсивная связь категорий (иерархия)
    CATEGORIES ||--o{ CATEGORIES : "parent_id (self-reference)"
    
    %% Связь категорий с номенклатурой
    CATEGORIES ||--o{ NOMENCLATURE : "имеет товары"
    
    %% Связь клиентов с заказами
    CLIENTS ||--o{ ORDERS : "создает заказы"
    
    %% Связь заказов с позициями заказа
    ORDERS ||--o{ ORDER_ITEMS : "содержит позиции"
    
    %% Связь номенклатуры с позициями заказа (многие-ко-многим)
    NOMENCLATURE ||--o{ ORDER_ITEMS : "входит в заказы"
```

### Описание таблиц

#### 1. **categories** (Категории)
Иерархическая структура категорий с неограниченным уровнем вложенности.

| Поле | Тип | Описание |
|------|-----|----------|
| `id` | INTEGER (PK) | Уникальный идентификатор |
| `name` | VARCHAR | Наименование категории |
| `parent_id` | INTEGER (FK) | Ссылка на родительскую категорию (NULL для корневых) |
| `created_at` | TIMESTAMP | Дата создания |
| `updated_at` | TIMESTAMP | Дата обновления |

**Особенности:**
- Рекурсивная связь (self-referencing)
- Каскадное удаление дочерних категорий при удалении родительской

#### 2. **nomenclature** (Номенклатура)
Товары каталога.

| Поле | Тип | Описание |
|------|-----|----------|
| `id` | INTEGER (PK) | Уникальный идентификатор |
| `name` | VARCHAR | Наименование товара |
| `quantity` | INTEGER | Количество на складе |
| `price` | NUMERIC(10,2) | Цена товара |
| `category_id` | INTEGER (FK) | Ссылка на категорию (может быть NULL) |
| `created_at` | TIMESTAMP | Дата создания |
| `updated_at` | TIMESTAMP | Дата обновления |

**Особенности:**
- При удалении категории связь обнуляется (SET NULL)
- Поле `quantity` используется для контроля остатков

#### 3. **clients** (Клиенты)
Информация о клиентах.

| Поле | Тип | Описание |
|------|-----|----------|
| `id` | INTEGER (PK) | Уникальный идентификатор |
| `name` | VARCHAR | Наименование клиента |
| `address` | VARCHAR | Адрес клиента |
| `created_at` | TIMESTAMP | Дата создания |
| `updated_at` | TIMESTAMP | Дата обновления |

#### 4. **orders** (Заказы)
Заказы клиентов.

| Поле | Тип | Описание |
|------|-----|----------|
| `id` | INTEGER (PK) | Уникальный идентификатор |
| `client_id` | INTEGER (FK) | Ссылка на клиента |
| `created_at` | TIMESTAMP | Дата создания заказа |
| `updated_at` | TIMESTAMP | Дата обновления |

**Особенности:**
- При удалении клиента все его заказы удаляются каскадно
- Индекс по `created_at` для быстрой фильтрации по дате

#### 5. **order_items** (Позиции заказа)
Позиции в заказах (связь многие-ко-многим между заказами и товарами).

| Поле | Тип | Описание |
|------|-----|----------|
| `id` | INTEGER (PK) | Уникальный идентификатор |
| `order_id` | INTEGER (FK) | Ссылка на заказ |
| `nomenclature_id` | INTEGER (FK) | Ссылка на товар |
| `quantity` | INTEGER | Количество товара в заказе |
| `price` | NUMERIC(10,2) | Цена товара на момент заказа (snapshot) |
| `created_at` | TIMESTAMP | Дата создания |
| `updated_at` | TIMESTAMP | Дата обновления |

**Особенности:**
- Поле `price` хранит историческую цену на момент создания заказа
- При удалении заказа или товара позиции удаляются каскадно
- Поддержка обновления количества существующей позиции

### Индексы

Для оптимизации производительности созданы следующие индексы:

- `ix_categories_parent_id` — поиск дочерних категорий
- `ix_nomenclature_category_id` — фильтрация товаров по категориям
- `ix_orders_client_id` — поиск заказов клиента
- `ix_orders_created_at` — фильтрация заказов по дате
- `ix_order_items_order_id` — поиск позиций заказа
- `ix_order_items_nomenclature_id` — поиск заказов по товару
- `ix_order_items_order_nomenclature` — составной индекс для оптимизации запросов

## 🚀 Установка и запуск

### Требования

- Python 3.12+
- Docker и Docker Compose (для контейнеризации)
- PostgreSQL 16 (если запуск без Docker)

### Быстрый старт с Docker Compose

1. **Клонируйте репозиторий:**
```bash
git clone <repository-url>
cd catalog-api
```

2. **Запустите приложение:**
```bash
docker-compose up --build
```

Приложение будет доступно по адресу: `http://localhost:8000`

API документация (Swagger): `http://localhost:8000/docs`
Альтернативная документация (ReDoc): `http://localhost:8000/redoc`

### Локальная установка

1. **Установите uv** (если еще не установлен):
```bash
# Windows (PowerShell)
powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"

# Linux/Mac
curl -LsSf https://astral.sh/uv/install.sh | sh
```

2. **Установите зависимости:**
```bash
uv sync
```

3. **Настройте переменные окружения:**

Создайте файл `.env` в корне проекта:
```env
DATABASE_URL=postgresql+asyncpg://catalog_user:catalog_password@localhost:5432/catalog_db
DB_HOST=localhost
DB_PORT=5432
DB_USER=catalog_user
DB_PASSWORD=catalog_password
DB_NAME=catalog_db
DEBUG=True
```

4. **Запустите PostgreSQL** (через Docker или локально):
```bash
docker-compose up db -d
```

5. **Примените миграции:**
```bash
uv run alembic upgrade head
```

6. **Запустите приложение:**
```bash
uv run uvicorn src.main:app --reload --host 0.0.0.0 --port 8000
```

## 📡 API Endpoints

### Базовые эндпоинты

- `GET /` — Корневой эндпоинт
- `GET /health` — Проверка здоровья приложения

### API v1

#### Заказы

- `POST /api/v1/orders/` — Добавить товар в заказ

**Запрос:**
```json
{
  "order_id": 1,
  "nomenclature_id": 1,
  "quantity": 2
}
```

**Ответ:**
```json
{
  "success": true,
  "data": {
    "order_id": 1,
    "nomenclature_id": 1,
    "quantity": 2,
    "total_quantity": 2,
    "message": "Товар добавлен в заказ в количестве 2"
  },
  "message": "Товар добавлен в заказ в количестве 2"
}
```

**Особенности:**
- Если товар уже есть в заказе, его количество увеличивается
- Автоматически проверяется наличие товара на складе
- Остатки на складе уменьшаются автоматически
- Операция выполняется в транзакции с блокировкой FOR UPDATE для предотвращения race conditions

### Документация API

После запуска приложения доступна интерактивная документация:

- **Swagger UI**: `http://localhost:8000/docs`
- **ReDoc**: `http://localhost:8000/redoc`

## 🧪 Тестирование

### Запуск тестов

```bash
# Все тесты
uv run pytest

# С подробным выводом
uv run pytest -v

# С покрытием кода
uv run pytest --cov=src

# Конкретный тест
uv run pytest tests/test_orders_endpoint.py
```

### Структура тестов

Тесты используют:
- **pytest** — фреймворк тестирования
- **pytest-asyncio** — поддержка асинхронных тестов
- **httpx** — HTTP клиент для тестирования API
- **aiosqlite** — SQLite в памяти для тестовой БД

Тесты изолированы и используют отдельную тестовую базу данных в памяти.

## 🔄 Миграции базы данных

### Создание новой миграции

```bash
uv run alembic revision --autogenerate -m "описание изменений"
```

### Применение миграций

```bash
# Применить все миграции
uv run alembic upgrade head

# Откатить последнюю миграцию
uv run alembic downgrade -1

# Применить конкретную миграцию
uv run alembic upgrade <revision>
```

### Просмотр истории миграций

```bash
uv run alembic history
```

## 🔒 Безопасность и производительность

### Защита от race conditions

При добавлении товара в заказ используется блокировка `FOR UPDATE` для предотвращения одновременного изменения остатков:

```python
# В OrderService.add_item_to_order()
nomenclature = await self.nomenclature_repository.get_by_id_for_update(
    nomenclature_id
)
```

### Транзакционность

Все операции добавления товара в заказ выполняются в единой транзакции:
- Проверка наличия товара
- Обновление/создание позиции заказа
- Уменьшение остатков на складе
- Коммит транзакции

При ошибке выполняется автоматический откат (rollback).

## 📝 Переменные окружения

| Переменная | Описание | По умолчанию |
|------------|----------|--------------|
| `DATABASE_URL` | URL подключения к БД | `postgresql+asyncpg://catalog_user:catalog_password@db:5432/catalog_db` |
| `DB_HOST` | Хост БД | `db` |
| `DB_PORT` | Порт БД | `5432` |
| `DB_USER` | Пользователь БД | `catalog_user` |
| `DB_PASSWORD` | Пароль БД | `catalog_password` |
| `DB_NAME` | Имя БД | `catalog_db` |
| `DEBUG` | Режим отладки | `False` |
| `PROJECT_NAME` | Название проекта | `Catalog API` |
| `PROJECT_VERSION` | Версия проекта | `0.1.0` |

## 🤝 Разработка

### Структура кода

Проект следует принципам:
- **Clean Architecture** — разделение на слои
- **Domain-Driven Design** — организация по доменам
- **SOLID** — принципы объектно-ориентированного проектирования
- **DRY** — избежание дублирования кода

### Линтинг и форматирование

```bash
# Проверка кода
uv run ruff check src/

# Автоисправление
uv run ruff check --fix src/

# Форматирование
uv run ruff format src/
```

## 📚 Дополнительная документация

- [DATABASE_SCHEMA.md](./DATABASE_SCHEMA.md) — подробная документация схемы базы данных
- [tests/README.md](./tests/README.md) — документация по тестированию
- [sql_queries.sql](./sql_queries.sql) — примеры SQL запросов

## 📄 Лицензия

Проект создан в образовательных целях.

## 👤 Автор

Проект разработан для управления каталогом товаров с поддержкой заказов.

---

**Версия:** 0.1.0  
**Последнее обновление:** 2024

