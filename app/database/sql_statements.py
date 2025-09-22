"""
SQL statements for the ProductItem API database
This file contains all SQL queries used throughout the application
"""

# Table creation
CREATE_PRODUCT_ITEMS_TABLE = """
CREATE TABLE IF NOT EXISTS product_items (
    id TEXT PRIMARY KEY,
    name TEXT NOT NULL,
    description TEXT,
    price TEXT NOT NULL,
    available_quantity INTEGER NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
)
"""

# ProductItem CRUD operations
INSERT_PRODUCT_ITEM = """
INSERT INTO product_items (id, name, description, price, available_quantity)
VALUES (?, ?, ?, ?, ?)
"""

SELECT_PRODUCT_BY_ID = """
SELECT id, name, description, price, available_quantity
FROM product_items WHERE id = ?
"""

SELECT_ALL_PRODUCTS = """
SELECT id, name, description, price, available_quantity
FROM product_items
ORDER BY created_at DESC
LIMIT ? OFFSET ?
"""

UPDATE_PRODUCT_ITEM = """
UPDATE product_items 
SET {set_clauses}, updated_at = CURRENT_TIMESTAMP
WHERE id = ?
"""

DELETE_PRODUCT_ITEM = """
DELETE FROM product_items WHERE id = ?
"""

# Search operations
SEARCH_PRODUCTS_BY_NAME = """
SELECT id, name, description, price, available_quantity
FROM product_items 
WHERE LOWER(name) LIKE LOWER(?)
ORDER BY created_at DESC
"""

SEARCH_PRODUCTS_BY_PRICE_RANGE = """
SELECT id, name, description, price, available_quantity
FROM product_items 
WHERE CAST(price AS DECIMAL) BETWEEN ? AND ?
ORDER BY created_at DESC
"""

SEARCH_PRODUCTS_COMBINED = """
SELECT id, name, description, price, available_quantity
FROM product_items 
WHERE 
    (? IS NULL OR LOWER(name) LIKE LOWER(?))
    AND (? IS NULL OR CAST(price AS DECIMAL) >= ?)
    AND (? IS NULL OR CAST(price AS DECIMAL) <= ?)
ORDER BY created_at DESC
"""

# Database management
DROP_PRODUCT_ITEMS_TABLE = """
DROP TABLE IF EXISTS product_items
"""

TRUNCATE_PRODUCT_ITEMS_TABLE = """
DELETE FROM product_items
"""

COUNT_PRODUCT_ITEMS = """
SELECT COUNT(*) as total FROM product_items
"""

# Index creation for better performance
CREATE_INDEX_NAME = """
CREATE INDEX IF NOT EXISTS idx_product_items_name ON product_items(name)
"""

CREATE_INDEX_PRICE = """
CREATE INDEX IF NOT EXISTS idx_product_items_price ON product_items(CAST(price AS DECIMAL))
"""

CREATE_INDEX_CREATED_AT = """
CREATE INDEX IF NOT EXISTS idx_product_items_created_at ON product_items(created_at)
"""
