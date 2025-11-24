-- SQL запросы для отчетов

-- ============================================================================
-- 1. Заполнение таблиц тестовыми данными
-- ============================================================================

-- Очистка существующих данных (опционально, раскомментируйте при необходимости)
-- TRUNCATE TABLE order_items CASCADE;
-- TRUNCATE TABLE orders CASCADE;
-- TRUNCATE TABLE nomenclature CASCADE;
-- TRUNCATE TABLE categories CASCADE;
-- TRUNCATE TABLE clients CASCADE;

-- 1.1. Заполнение таблицы categories (категории)
-- Сначала добавляем категории первого уровня
INSERT INTO categories (id, name, parent_id, created_at, updated_at) VALUES
(1, 'Электроника', NULL, NOW() - INTERVAL '30 days', NOW() - INTERVAL '30 days'),
(2, 'Одежда', NULL, NOW() - INTERVAL '30 days', NOW() - INTERVAL '30 days'),
(3, 'Продукты питания', NULL, NOW() - INTERVAL '30 days', NOW() - INTERVAL '30 days'),
(4, 'Книги', NULL, NOW() - INTERVAL '30 days', NOW() - INTERVAL '30 days')
ON CONFLICT (id) DO NOTHING;

-- Добавляем дочерние категории
INSERT INTO categories (id, name, parent_id, created_at, updated_at) VALUES
(5, 'Смартфоны', 1, NOW() - INTERVAL '25 days', NOW() - INTERVAL '25 days'),
(6, 'Ноутбуки', 1, NOW() - INTERVAL '25 days', NOW() - INTERVAL '25 days'),
(7, 'Планшеты', 1, NOW() - INTERVAL '25 days', NOW() - INTERVAL '25 days'),
(8, 'Мужская одежда', 2, NOW() - INTERVAL '25 days', NOW() - INTERVAL '25 days'),
(9, 'Женская одежда', 2, NOW() - INTERVAL '25 days', NOW() - INTERVAL '25 days'),
(10, 'Детская одежда', 2, NOW() - INTERVAL '25 days', NOW() - INTERVAL '25 days'),
(11, 'Молочные продукты', 3, NOW() - INTERVAL '25 days', NOW() - INTERVAL '25 days'),
(12, 'Хлебобулочные изделия', 3, NOW() - INTERVAL '25 days', NOW() - INTERVAL '25 days'),
(13, 'Художественная литература', 4, NOW() - INTERVAL '25 days', NOW() - INTERVAL '25 days'),
(14, 'Техническая литература', 4, NOW() - INTERVAL '25 days', NOW() - INTERVAL '25 days')
ON CONFLICT (id) DO NOTHING;

-- Добавляем категории третьего уровня
INSERT INTO categories (id, name, parent_id, created_at, updated_at) VALUES
(15, 'Android смартфоны', 5, NOW() - INTERVAL '20 days', NOW() - INTERVAL '20 days'),
(16, 'iPhone', 5, NOW() - INTERVAL '20 days', NOW() - INTERVAL '20 days'),
(17, 'Игровые ноутбуки', 6, NOW() - INTERVAL '20 days', NOW() - INTERVAL '20 days'),
(18, 'Офисные ноутбуки', 6, NOW() - INTERVAL '20 days', NOW() - INTERVAL '20 days')
ON CONFLICT (id) DO NOTHING;

-- 1.2. Заполнение таблицы clients (клиенты)
INSERT INTO clients (id, name, address, created_at, updated_at) VALUES
(1, 'ООО "Ромашка"', 'г. Москва, ул. Ленина, д. 10', NOW() - INTERVAL '60 days', NOW() - INTERVAL '60 days'),
(2, 'ИП Иванов Иван Иванович', 'г. Санкт-Петербург, пр. Невский, д. 25', NOW() - INTERVAL '55 days', NOW() - INTERVAL '55 days'),
(3, 'ООО "Солнышко"', 'г. Казань, ул. Баумана, д. 5', NOW() - INTERVAL '50 days', NOW() - INTERVAL '50 days'),
(4, 'ИП Петрова Мария Сергеевна', 'г. Екатеринбург, ул. Мира, д. 15', NOW() - INTERVAL '45 days', NOW() - INTERVAL '45 days'),
(5, 'ООО "Вектор"', 'г. Новосибирск, ул. Красный проспект, д. 30', NOW() - INTERVAL '40 days', NOW() - INTERVAL '40 days')
ON CONFLICT (id) DO NOTHING;

-- 1.3. Заполнение таблицы nomenclature (номенклатура)
INSERT INTO nomenclature (id, name, quantity, price, category_id, created_at, updated_at) VALUES
-- Электроника - Смартфоны
(1, 'Смартфон Samsung Galaxy S23', 50, 59999.00, 15, NOW() - INTERVAL '40 days', NOW() - INTERVAL '40 days'),
(2, 'Смартфон iPhone 15 Pro', 30, 99999.00, 16, NOW() - INTERVAL '40 days', NOW() - INTERVAL '40 days'),
(3, 'Смартфон Xiaomi Redmi Note 12', 100, 19999.00, 15, NOW() - INTERVAL '40 days', NOW() - INTERVAL '40 days'),
-- Электроника - Ноутбуки
(4, 'Ноутбук ASUS ROG Strix G15', 20, 89999.00, 17, NOW() - INTERVAL '40 days', NOW() - INTERVAL '40 days'),
(5, 'Ноутбук Lenovo ThinkPad E14', 35, 54999.00, 18, NOW() - INTERVAL '40 days', NOW() - INTERVAL '40 days'),
(6, 'Ноутбук MacBook Pro 14"', 15, 149999.00, 18, NOW() - INTERVAL '40 days', NOW() - INTERVAL '40 days'),
-- Электроника - Планшеты
(7, 'Планшет iPad Air', 25, 49999.00, 7, NOW() - INTERVAL '40 days', NOW() - INTERVAL '40 days'),
(8, 'Планшет Samsung Galaxy Tab S9', 30, 44999.00, 7, NOW() - INTERVAL '40 days', NOW() - INTERVAL '40 days'),
-- Одежда - Мужская
(9, 'Джинсы Levi''s 501', 80, 4999.00, 8, NOW() - INTERVAL '40 days', NOW() - INTERVAL '40 days'),
(10, 'Футболка Nike Dri-FIT', 120, 2999.00, 8, NOW() - INTERVAL '40 days', NOW() - INTERVAL '40 days'),
(11, 'Кроссовки Adidas Ultraboost', 60, 8999.00, 8, NOW() - INTERVAL '40 days', NOW() - INTERVAL '40 days'),
-- Одежда - Женская
(12, 'Платье Zara', 90, 3999.00, 9, NOW() - INTERVAL '40 days', NOW() - INTERVAL '40 days'),
(13, 'Джинсы женские Levi''s', 70, 4499.00, 9, NOW() - INTERVAL '40 days', NOW() - INTERVAL '40 days'),
(14, 'Туфли на каблуке', 50, 5999.00, 9, NOW() - INTERVAL '40 days', NOW() - INTERVAL '40 days'),
-- Продукты питания - Молочные продукты
(15, 'Молоко 3.2% 1л', 200, 89.00, 11, NOW() - INTERVAL '40 days', NOW() - INTERVAL '40 days'),
(16, 'Йогурт питьевой 500мл', 150, 129.00, 11, NOW() - INTERVAL '40 days', NOW() - INTERVAL '40 days'),
(17, 'Сыр Российский 500г', 100, 399.00, 11, NOW() - INTERVAL '40 days', NOW() - INTERVAL '40 days'),
-- Продукты питания - Хлебобулочные изделия
(18, 'Хлеб белый нарезной', 300, 59.00, 12, NOW() - INTERVAL '40 days', NOW() - INTERVAL '40 days'),
(19, 'Булочка сдобная', 250, 35.00, 12, NOW() - INTERVAL '40 days', NOW() - INTERVAL '40 days'),
(20, 'Батон нарезной', 180, 49.00, 12, NOW() - INTERVAL '40 days', NOW() - INTERVAL '40 days'),
-- Книги - Художественная литература
(21, 'Война и мир (Л.Н. Толстой)', 40, 1299.00, 13, NOW() - INTERVAL '40 days', NOW() - INTERVAL '40 days'),
(22, 'Преступление и наказание (Ф.М. Достоевский)', 35, 899.00, 13, NOW() - INTERVAL '40 days', NOW() - INTERVAL '40 days'),
(23, 'Мастер и Маргарита (М.А. Булгаков)', 45, 999.00, 13, NOW() - INTERVAL '40 days', NOW() - INTERVAL '40 days'),
-- Книги - Техническая литература
(24, 'Python для начинающих', 60, 1499.00, 14, NOW() - INTERVAL '40 days', NOW() - INTERVAL '40 days'),
(25, 'PostgreSQL: Основы языка SQL', 50, 1799.00, 14, NOW() - INTERVAL '40 days', NOW() - INTERVAL '40 days'),
-- Товары без категории
(26, 'Сувенирная кружка', 200, 299.00, NULL, NOW() - INTERVAL '40 days', NOW() - INTERVAL '40 days'),
(27, 'Блокнот А5', 150, 199.00, NULL, NOW() - INTERVAL '40 days', NOW() - INTERVAL '40 days')
ON CONFLICT (id) DO NOTHING;

-- 1.4. Заполнение таблицы orders (заказы)
INSERT INTO orders (id, client_id, created_at, updated_at) VALUES
(1, 1, NOW() - INTERVAL '20 days', NOW() - INTERVAL '20 days'),
(2, 2, NOW() - INTERVAL '18 days', NOW() - INTERVAL '18 days'),
(3, 1, NOW() - INTERVAL '15 days', NOW() - INTERVAL '15 days'),
(4, 3, NOW() - INTERVAL '12 days', NOW() - INTERVAL '12 days'),
(5, 2, NOW() - INTERVAL '10 days', NOW() - INTERVAL '10 days'),
(6, 4, NOW() - INTERVAL '8 days', NOW() - INTERVAL '8 days'),
(7, 5, NOW() - INTERVAL '5 days', NOW() - INTERVAL '5 days'),
(8, 1, NOW() - INTERVAL '3 days', NOW() - INTERVAL '3 days'),
(9, 3, NOW() - INTERVAL '2 days', NOW() - INTERVAL '2 days'),
(10, 2, NOW() - INTERVAL '1 day', NOW() - INTERVAL '1 day'),
-- Заказы за последний месяц для тестирования отчета топ-5
(11, 4, NOW() - INTERVAL '25 days', NOW() - INTERVAL '25 days'),
(12, 5, NOW() - INTERVAL '22 days', NOW() - INTERVAL '22 days'),
(13, 1, NOW() - INTERVAL '20 days', NOW() - INTERVAL '20 days'),
(14, 3, NOW() - INTERVAL '18 days', NOW() - INTERVAL '18 days'),
(15, 2, NOW() - INTERVAL '15 days', NOW() - INTERVAL '15 days')
ON CONFLICT (id) DO NOTHING;

-- 1.5. Заполнение таблицы order_items (позиции заказов)
INSERT INTO order_items (id, order_id, nomenclature_id, quantity, price, created_at, updated_at) VALUES
-- Заказ 1
(1, 1, 1, 2, 59999.00, NOW() - INTERVAL '20 days', NOW() - INTERVAL '20 days'),
(2, 1, 4, 1, 89999.00, NOW() - INTERVAL '20 days', NOW() - INTERVAL '20 days'),
(3, 1, 9, 3, 4999.00, NOW() - INTERVAL '20 days', NOW() - INTERVAL '20 days'),
-- Заказ 2
(4, 2, 2, 1, 99999.00, NOW() - INTERVAL '18 days', NOW() - INTERVAL '18 days'),
(5, 2, 12, 2, 3999.00, NOW() - INTERVAL '18 days', NOW() - INTERVAL '18 days'),
(6, 2, 21, 1, 1299.00, NOW() - INTERVAL '18 days', NOW() - INTERVAL '18 days'),
-- Заказ 3
(7, 3, 3, 5, 19999.00, NOW() - INTERVAL '15 days', NOW() - INTERVAL '15 days'),
(8, 3, 15, 10, 89.00, NOW() - INTERVAL '15 days', NOW() - INTERVAL '15 days'),
(9, 3, 18, 5, 59.00, NOW() - INTERVAL '15 days', NOW() - INTERVAL '15 days'),
-- Заказ 4
(10, 4, 5, 2, 54999.00, NOW() - INTERVAL '12 days', NOW() - INTERVAL '12 days'),
(11, 4, 24, 3, 1499.00, NOW() - INTERVAL '12 days', NOW() - INTERVAL '12 days'),
-- Заказ 5
(12, 5, 7, 1, 49999.00, NOW() - INTERVAL '10 days', NOW() - INTERVAL '10 days'),
(13, 5, 10, 4, 2999.00, NOW() - INTERVAL '10 days', NOW() - INTERVAL '10 days'),
-- Заказ 6
(14, 6, 11, 2, 8999.00, NOW() - INTERVAL '8 days', NOW() - INTERVAL '8 days'),
(15, 6, 13, 3, 4499.00, NOW() - INTERVAL '8 days', NOW() - INTERVAL '8 days'),
-- Заказ 7
(16, 7, 6, 1, 149999.00, NOW() - INTERVAL '5 days', NOW() - INTERVAL '5 days'),
(17, 7, 25, 2, 1799.00, NOW() - INTERVAL '5 days', NOW() - INTERVAL '5 days'),
-- Заказ 8
(18, 8, 8, 2, 44999.00, NOW() - INTERVAL '3 days', NOW() - INTERVAL '3 days'),
(19, 8, 16, 6, 129.00, NOW() - INTERVAL '3 days', NOW() - INTERVAL '3 days'),
-- Заказ 9
(20, 9, 14, 1, 5999.00, NOW() - INTERVAL '2 days', NOW() - INTERVAL '2 days'),
(21, 9, 17, 2, 399.00, NOW() - INTERVAL '2 days', NOW() - INTERVAL '2 days'),
(22, 9, 19, 10, 35.00, NOW() - INTERVAL '2 days', NOW() - INTERVAL '2 days'),
-- Заказ 10
(23, 10, 20, 8, 49.00, NOW() - INTERVAL '1 day', NOW() - INTERVAL '1 day'),
(24, 10, 22, 1, 899.00, NOW() - INTERVAL '1 day', NOW() - INTERVAL '1 day'),
(25, 10, 23, 2, 999.00, NOW() - INTERVAL '1 day', NOW() - INTERVAL '1 day'),
-- Заказы за последний месяц для тестирования отчета топ-5
-- Заказ 11 (большое количество популярного товара)
(26, 11, 3, 20, 19999.00, NOW() - INTERVAL '25 days', NOW() - INTERVAL '25 days'),
(27, 11, 15, 30, 89.00, NOW() - INTERVAL '25 days', NOW() - INTERVAL '25 days'),
-- Заказ 12
(28, 12, 1, 3, 59999.00, NOW() - INTERVAL '22 days', NOW() - INTERVAL '22 days'),
(29, 12, 3, 10, 19999.00, NOW() - INTERVAL '22 days', NOW() - INTERVAL '22 days'),
-- Заказ 13
(30, 13, 15, 50, 89.00, NOW() - INTERVAL '20 days', NOW() - INTERVAL '20 days'),
(31, 13, 18, 20, 59.00, NOW() - INTERVAL '20 days', NOW() - INTERVAL '20 days'),
-- Заказ 14
(32, 14, 3, 15, 19999.00, NOW() - INTERVAL '18 days', NOW() - INTERVAL '18 days'),
(33, 14, 9, 10, 4999.00, NOW() - INTERVAL '18 days', NOW() - INTERVAL '18 days'),
-- Заказ 15
(34, 15, 18, 25, 59.00, NOW() - INTERVAL '15 days', NOW() - INTERVAL '15 days'),
(35, 15, 19, 30, 35.00, NOW() - INTERVAL '15 days', NOW() - INTERVAL '15 days')
ON CONFLICT (id) DO NOTHING;

-- Примечание: Сброс последовательностей больше не требуется!
-- Триггеры автоматически синхронизируют последовательности после каждого INSERT
-- благодаря функции sync_sequence_after_insert(), созданной в миграции 6db1966135b4

-- ============================================================================
-- 2. SQL запросы для отчетов
-- ============================================================================

-- 2.1. Получение информации о сумме товаров заказанных под каждого клиента
-- (Наименование клиента, сумма)
SELECT 
    c.name AS client_name,
    COALESCE(SUM(oi.quantity * oi.price), 0) AS total_amount
FROM 
    clients c
LEFT JOIN 
    orders o ON c.id = o.client_id
LEFT JOIN 
    order_items oi ON o.id = oi.order_id
GROUP BY 
    c.id, c.name
ORDER BY 
    total_amount DESC;


-- 2.2. Найти количество дочерних элементов первого уровня вложенности 
-- для категорий номенклатуры
SELECT 
    c.id,
    c.name AS category_name,
    COUNT(child.id) AS children_count
FROM 
    categories c
LEFT JOIN 
    categories child ON child.parent_id = c.id
GROUP BY 
    c.id, c.name
ORDER BY 
    c.id;


-- 2.3.1. Топ-5 самых покупаемых товаров за последний месяц
-- (по количеству штук в заказах)
-- В отчете: Наименование товара, Категория 1-го уровня, Общее количество проданных штук
-- Альтернативный вариант запроса 2.3.1 без использования рекурсивного CTE
-- (более простой, но менее эффективный для глубоких деревьев)
SELECT 
    n.name AS nomenclature_name,
    COALESCE(
        (SELECT c1.name 
         FROM categories c1 
         WHERE c1.id = (
             WITH RECURSIVE category_path AS (
                 SELECT id, parent_id, name
                 FROM categories
                 WHERE id = n.category_id
                 
                 UNION ALL
                 
                 SELECT c.id, c.parent_id, c.name
                 FROM categories c
                 INNER JOIN category_path cp ON c.id = cp.parent_id
             )
             SELECT id FROM category_path WHERE parent_id IS NULL LIMIT 1
         )
        ), 
        'Без категории'
    ) AS first_level_category,
    SUM(oi.quantity) AS total_sold_quantity
FROM 
    order_items oi
INNER JOIN 
    orders o ON oi.order_id = o.id
INNER JOIN 
    nomenclature n ON oi.nomenclature_id = n.id
WHERE 
    o.created_at >= NOW() - INTERVAL '1 month'
GROUP BY 
    n.id, n.name, n.category_id
ORDER BY 
    total_sold_quantity DESC
LIMIT 5;


-- 2.3.2. Анализ и предложения по оптимизации

-- Рекомендации по оптимизации:

-- 1. Индексы для улучшения производительности:
CREATE INDEX idx_orders_client_id ON orders(client_id);
CREATE INDEX idx_orders_created_at ON orders(created_at);
CREATE INDEX idx_order_items_order_id ON order_items(order_id);
CREATE INDEX idx_order_items_nomenclature_id ON order_items(nomenclature_id);
CREATE INDEX idx_categories_parent_id ON categories(parent_id);
CREATE INDEX idx_nomenclature_category_id ON nomenclature(category_id);

-- 2. Составной индекс для запроса топ-5 товаров:
CREATE INDEX idx_order_items_order_nomenclature ON order_items(order_id, nomenclature_id);
CREATE INDEX idx_orders_created_at_client ON orders(created_at, client_id);

-- 3. Материализованное представление для отчета топ-5 товаров:
-- (требует периодического обновления, но значительно ускоряет запросы)
CREATE MATERIALIZED VIEW mv_top_sold_items_monthly AS
WITH RECURSIVE top_level_categories AS (
    SELECT id, name, id AS root_category_id, name AS root_category_name
    FROM categories
    WHERE parent_id IS NULL
    
    UNION ALL
    
    SELECT 
        c.id, 
        c.name,
        tlc.root_category_id,
        tlc.root_category_name
    FROM categories c
    INNER JOIN top_level_categories tlc ON c.parent_id = tlc.id
    WHERE c.id != tlc.id  -- Защита от циклических ссылок
)
SELECT 
    n.id AS nomenclature_id,
    n.name AS nomenclature_name,
    COALESCE(tlc.root_category_name, 'Без категории') AS first_level_category,
    SUM(oi.quantity) AS total_sold_quantity,
    MAX(o.created_at) AS last_order_date
FROM 
    order_items oi
INNER JOIN 
    orders o ON oi.order_id = o.id
INNER JOIN 
    nomenclature n ON oi.nomenclature_id = n.id
LEFT JOIN 
    top_level_categories tlc ON n.category_id = tlc.id
WHERE 
    o.created_at >= DATE_TRUNC('month', CURRENT_DATE)
GROUP BY 
    n.id, n.name, tlc.root_category_name;

-- Индекс для материализованного представления:
CREATE INDEX idx_mv_top_sold_nomenclature_id ON mv_top_sold_items_monthly(nomenclature_id);
CREATE INDEX idx_mv_top_sold_quantity ON mv_top_sold_items_monthly(total_sold_quantity DESC);

-- 4. Денормализация для категорий первого уровня:
-- Добавить поле root_category_id в таблицу nomenclature для быстрого доступа
-- ALTER TABLE nomenclature ADD COLUMN root_category_id INTEGER;
-- CREATE INDEX idx_nomenclature_root_category_id ON nomenclature(root_category_id);

-- 5. Партиционирование таблицы orders по дате создания:
-- (для PostgreSQL)
-- CREATE TABLE orders_partitioned (
--     LIKE orders INCLUDING ALL
-- ) PARTITION BY RANGE (created_at);
-- 
-- CREATE TABLE orders_2024_01 PARTITION OF orders_partitioned
--     FOR VALUES FROM ('2024-01-01') TO ('2024-02-01');
-- CREATE TABLE orders_2024_02 PARTITION OF orders_partitioned
--     FOR VALUES FROM ('2024-02-01') TO ('2024-03-01');
-- и т.д.

-- 6. Кэширование на уровне приложения для часто запрашиваемых данных

-- 7. Использование read replicas для отчетных запросов

