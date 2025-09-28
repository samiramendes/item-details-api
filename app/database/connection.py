import sqlite3
from contextlib import contextmanager
from typing import Generator
from pathlib import Path

from app.database.sql_statements import (
    CREATE_PRODUCT_ITEMS_TABLE,
    CREATE_INDEX_NAME,
    CREATE_INDEX_PRICE,
    CREATE_INDEX_CREATED_AT,
    CREATE_USERS_TABLE,
    CREATE_INDEX_USER_EMAIL,
    CREATE_INDEX_USER_NAME,
    CREATE_INDEX_USER_CREATED_AT,
)


class DatabaseConnection:
    """Database connection manager using SQLite"""
    
    def __init__(self, db_path: str = "product_items.db"):
        self.db_path = db_path
        self._ensure_database_directory()
        self._create_tables()
    
    def _ensure_database_directory(self):
        """Ensure the database directory exists"""
        db_dir = Path(self.db_path).parent
        db_dir.mkdir(parents=True, exist_ok=True)
    
    def _create_tables(self):
        """Create all tables and indexes if they don't exist"""
        with self.get_connection() as conn:
            cursor = conn.cursor()
            
            # Create product_items table
            cursor.execute(CREATE_PRODUCT_ITEMS_TABLE)
            
            # Create users table
            cursor.execute(CREATE_USERS_TABLE)
            
            # Try to add new columns to existing table (for migration)
            try:
                # Check if columns already exist by trying to add them
                cursor.execute("ALTER TABLE product_items ADD COLUMN image_url TEXT;")
            except sqlite3.OperationalError:
                pass  # Column already exists
            
            try:
                cursor.execute("ALTER TABLE product_items ADD COLUMN rating REAL;")
            except sqlite3.OperationalError:
                pass  # Column already exists
            
            try:
                cursor.execute("ALTER TABLE product_items ADD COLUMN specifications TEXT;")
            except sqlite3.OperationalError:
                pass  # Column already exists
            
            # Create indexes for better performance
            cursor.execute(CREATE_INDEX_NAME)
            cursor.execute(CREATE_INDEX_PRICE)
            cursor.execute(CREATE_INDEX_CREATED_AT)
            
            # Create user indexes
            cursor.execute(CREATE_INDEX_USER_EMAIL)
            cursor.execute(CREATE_INDEX_USER_NAME)
            cursor.execute(CREATE_INDEX_USER_CREATED_AT)
            
            conn.commit()
    
    @contextmanager
    def get_connection(self) -> Generator[sqlite3.Connection, None, None]:
        """Context manager for database connections"""
        conn = None
        try:
            conn = sqlite3.connect(self.db_path)
            conn.row_factory = sqlite3.Row  # Enable column access by name
            yield conn
        except Exception as e:
            if conn:
                conn.rollback()
            raise e
        finally:
            if conn:
                conn.close()


# Global database instance
db_connection = DatabaseConnection()
