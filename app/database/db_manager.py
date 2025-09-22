"""
Database management utilities for the ProductItem API
This module provides functions to populate, clear, and manage the database
"""

import sqlite3
from typing import List, Optional
from decimal import Decimal
from uuid import UUID

from app.database.connection import db_connection
from app.database.sql_statements import (
    CREATE_PRODUCT_ITEMS_TABLE,
    CREATE_INDEX_NAME,
    CREATE_INDEX_PRICE,
    CREATE_INDEX_CREATED_AT,
    INSERT_PRODUCT_ITEM,
    TRUNCATE_PRODUCT_ITEMS_TABLE,
    COUNT_PRODUCT_ITEMS,
    DROP_PRODUCT_ITEMS_TABLE
)
from app.database.seed_data import SAMPLE_PRODUCTS
from app.models.product_item import ProductItem, ProductItemCreate


class DatabaseManager:
    """Database management class for CRUD operations and maintenance"""
    
    def __init__(self):
        self.connection = db_connection
    
    def create_tables(self) -> bool:
        """Create all database tables and indexes"""
        try:
            with self.connection.get_connection() as conn:
                cursor = conn.cursor()
                
                # Create main table
                cursor.execute(CREATE_PRODUCT_ITEMS_TABLE)
                
                # Create indexes for better performance
                cursor.execute(CREATE_INDEX_NAME)
                cursor.execute(CREATE_INDEX_PRICE)
                cursor.execute(CREATE_INDEX_CREATED_AT)
                
                conn.commit()
                print("✅ Database tables and indexes created successfully")
                return True
        except Exception as e:
            print(f"❌ Error creating tables: {e}")
            return False
    
    def drop_tables(self) -> bool:
        """Drop all database tables (WARNING: This will delete all data)"""
        try:
            with self.connection.get_connection() as conn:
                cursor = conn.cursor()
                cursor.execute(DROP_PRODUCT_ITEMS_TABLE)
                conn.commit()
                print("✅ Database tables dropped successfully")
                return True
        except Exception as e:
            print(f"❌ Error dropping tables: {e}")
            return False
    
    def clear_data(self) -> bool:
        """Clear all data from tables (keeps table structure)"""
        try:
            with self.connection.get_connection() as conn:
                cursor = conn.cursor()
                cursor.execute(TRUNCATE_PRODUCT_ITEMS_TABLE)
                conn.commit()
                print("✅ Database data cleared successfully")
                return True
        except Exception as e:
            print(f"❌ Error clearing data: {e}")
            return False
    
    def get_record_count(self) -> int:
        """Get total number of records in the database"""
        try:
            with self.connection.get_connection() as conn:
                cursor = conn.cursor()
                cursor.execute(COUNT_PRODUCT_ITEMS)
                result = cursor.fetchone()
                return result['total'] if result else 0
        except Exception as e:
            print(f"❌ Error getting record count: {e}")
            return 0
    
    def seed_database(self, sample_data: Optional[List[dict]] = None) -> bool:
        """Populate database with sample data"""
        if sample_data is None:
            sample_data = SAMPLE_PRODUCTS
        
        try:
            with self.connection.get_connection() as conn:
                cursor = conn.cursor()
                
                # Clear existing data first
                cursor.execute(TRUNCATE_PRODUCT_ITEMS_TABLE)
                
                # Insert sample data
                for product_data in sample_data:
                    # Create ProductItemCreate instance for validation
                    product_create = ProductItemCreate(**product_data)
                    product = ProductItem(
                        name=product_create.name,
                        description=product_create.description,
                        price=product_create.price,
                        available_quantity=product_create.available_quantity
                    )
                    
                    cursor.execute(INSERT_PRODUCT_ITEM, (
                        str(product.id),
                        product.name,
                        product.description,
                        str(product.price),
                        product.available_quantity
                    ))
                
                conn.commit()
                print(f"✅ Database seeded with {len(sample_data)} products")
                return True
        except Exception as e:
            print(f"❌ Error seeding database: {e}")
            return False
    
    def reset_database(self) -> bool:
        """Reset database: drop tables, recreate, and seed with sample data"""
        print("🔄 Resetting database...")
        
        # Drop tables
        if not self.drop_tables():
            return False
        
        # Create tables
        if not self.create_tables():
            return False
        
        # Seed with sample data
        if not self.seed_database():
            return False
        
        print("✅ Database reset completed successfully")
        return True
    
    def backup_database(self, backup_path: str) -> bool:
        """Create a backup of the database"""
        try:
            import shutil
            shutil.copy2(self.connection.db_path, backup_path)
            print(f"✅ Database backed up to {backup_path}")
            return True
        except Exception as e:
            print(f"❌ Error creating backup: {e}")
            return False
    
    def restore_database(self, backup_path: str) -> bool:
        """Restore database from backup"""
        try:
            import shutil
            shutil.copy2(backup_path, self.connection.db_path)
            print(f"✅ Database restored from {backup_path}")
            return True
        except Exception as e:
            print(f"❌ Error restoring database: {e}")
            return False


# Convenience functions for direct use
def populate_database():
    """Populate database with sample data"""
    manager = DatabaseManager()
    return manager.seed_database()


def clear_database():
    """Clear all data from database"""
    manager = DatabaseManager()
    return manager.clear_data()


def reset_database():
    """Reset database completely"""
    manager = DatabaseManager()
    return manager.reset_database()


def get_database_info():
    """Get database information"""
    manager = DatabaseManager()
    count = manager.get_record_count()
    print(f"📊 Database contains {count} product items")
    return count
