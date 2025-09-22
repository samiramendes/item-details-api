import sqlite3
from contextlib import contextmanager
from typing import Generator
import os
from pathlib import Path

from app.database.sql_statements import (
    CREATE_PRODUCT_ITEMS_TABLE,
    CREATE_INDEX_NAME,
    CREATE_INDEX_PRICE,
    CREATE_INDEX_CREATED_AT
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
        """Create the product_items table and indexes if they don't exist"""
        with self.get_connection() as conn:
            cursor = conn.cursor()
            
            # Create main table
            cursor.execute(CREATE_PRODUCT_ITEMS_TABLE)
            
            # Create indexes for better performance
            cursor.execute(CREATE_INDEX_NAME)
            cursor.execute(CREATE_INDEX_PRICE)
            cursor.execute(CREATE_INDEX_CREATED_AT)
            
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
