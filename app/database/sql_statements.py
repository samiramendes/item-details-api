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
    vendor_id TEXT NOT NULL,
    image_url TEXT,
    rating REAL,
    specifications TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (vendor_id) REFERENCES users(id) ON DELETE CASCADE
)
"""

# ProductItem CRUD operations
INSERT_PRODUCT_ITEM = """
INSERT INTO product_items (id, name, description, price, available_quantity, vendor_id, image_url, rating, specifications)
VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
"""

SELECT_PRODUCT_BY_ID = """
SELECT id, name, description, price, available_quantity, vendor_id, image_url, rating, specifications
FROM product_items WHERE id = ?
"""

SELECT_ALL_PRODUCTS = """
SELECT id, name, description, price, available_quantity, vendor_id, image_url, rating, specifications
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
SELECT id, name, description, price, available_quantity, vendor_id, image_url, rating, specifications
FROM product_items 
WHERE LOWER(name) LIKE LOWER(?)
ORDER BY created_at DESC
"""

SEARCH_PRODUCTS_BY_PRICE_RANGE = """
SELECT id, name, description, price, available_quantity, vendor_id, image_url, rating, specifications
FROM product_items 
WHERE CAST(price AS DECIMAL) BETWEEN ? AND ?
ORDER BY created_at DESC
"""

SEARCH_PRODUCTS_COMBINED = """
SELECT id, name, description, price, available_quantity, vendor_id, image_url, rating, specifications
FROM product_items 
WHERE 
    (? IS NULL OR LOWER(name) LIKE LOWER(?))
    AND (? IS NULL OR CAST(price AS DECIMAL) >= ?)
    AND (? IS NULL OR CAST(price AS DECIMAL) <= ?)
ORDER BY created_at DESC
"""

SELECT_PRODUCTS_BY_VENDOR = """
SELECT id, name, description, price, available_quantity, vendor_id, image_url, rating, specifications
FROM product_items 
WHERE vendor_id = ?
ORDER BY created_at DESC
LIMIT ? OFFSET ?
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

# User table creation
CREATE_USERS_TABLE = """
CREATE TABLE IF NOT EXISTS users (
    id TEXT PRIMARY KEY,
    name TEXT NOT NULL,
    email TEXT UNIQUE NOT NULL,
    hashed_password TEXT NOT NULL,
    is_active BOOLEAN DEFAULT TRUE,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
)
"""

# User CRUD operations
INSERT_USER = """
INSERT INTO users (id, name, email, hashed_password, is_active)
VALUES (?, ?, ?, ?, ?)
"""

SELECT_USER_BY_ID = """
SELECT id, name, email, hashed_password, is_active, created_at, updated_at
FROM users WHERE id = ?
"""

SELECT_USER_BY_EMAIL = """
SELECT id, name, email, hashed_password, is_active, created_at, updated_at
FROM users WHERE email = ?
"""

SELECT_ALL_USERS = """
SELECT id, name, email, hashed_password, is_active, created_at, updated_at
FROM users
ORDER BY created_at DESC
LIMIT ? OFFSET ?
"""

UPDATE_USER = """
UPDATE users 
SET {set_clauses}, updated_at = CURRENT_TIMESTAMP
WHERE id = ?
"""

DELETE_USER = """
DELETE FROM users WHERE id = ?
"""

# User search operations
SEARCH_USERS_BY_NAME = """
SELECT id, name, email, hashed_password, is_active, created_at, updated_at
FROM users 
WHERE LOWER(name) LIKE LOWER(?)
ORDER BY created_at DESC
"""

# User indexes
CREATE_INDEX_USER_EMAIL = """
CREATE INDEX IF NOT EXISTS idx_users_email ON users(email)
"""

CREATE_INDEX_USER_NAME = """
CREATE INDEX IF NOT EXISTS idx_users_name ON users(name)
"""

CREATE_INDEX_USER_CREATED_AT = """
CREATE INDEX IF NOT EXISTS idx_users_created_at ON users(created_at)
"""

# User management
DROP_USERS_TABLE = """
DROP TABLE IF EXISTS users
"""

TRUNCATE_USERS_TABLE = """
DELETE FROM users
"""

COUNT_USERS = """
SELECT COUNT(*) as total FROM users
"""
