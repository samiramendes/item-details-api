"""
Database management utilities for the ProductItem API
This module provides functions to populate, clear, and manage the database
"""

import sqlite3
import json
from typing import List, Optional

from app.database.connection import db_connection
from app.database.sql_statements import (
    CREATE_PRODUCT_ITEMS_TABLE,
    CREATE_INDEX_NAME,
    CREATE_INDEX_PRICE,
    CREATE_INDEX_CREATED_AT,
    INSERT_PRODUCT_ITEM,
    TRUNCATE_PRODUCT_ITEMS_TABLE,
    COUNT_PRODUCT_ITEMS,
    DROP_PRODUCT_ITEMS_TABLE,
    CREATE_USERS_TABLE,
    CREATE_INDEX_USER_EMAIL,
    CREATE_INDEX_USER_NAME,
    CREATE_INDEX_USER_CREATED_AT,
    INSERT_USER,
    TRUNCATE_USERS_TABLE,
    COUNT_USERS,
    DROP_USERS_TABLE
)
from app.database.seed_data import SAMPLE_PRODUCTS, SAMPLE_USERS
from app.models.product_item import ProductItem, ProductItemCreate
from app.models.user import UserCreate
from app.services.user_service import UserService
from app.repositories.user_repository import UserRepository


class DatabaseManager:
    """Database management class for CRUD operations and maintenance"""
    
    def __init__(self):
        self.connection = db_connection
    
    def create_tables(self) -> bool:
        """Create all database tables and indexes"""
        try:
            with self.connection.get_connection() as conn:
                cursor = conn.cursor()
                
                # Create product_items table
                cursor.execute(CREATE_PRODUCT_ITEMS_TABLE)
                
                # Create users table
                cursor.execute(CREATE_USERS_TABLE)
                
                # Create indexes for better performance
                cursor.execute(CREATE_INDEX_NAME)
                cursor.execute(CREATE_INDEX_PRICE)
                cursor.execute(CREATE_INDEX_CREATED_AT)
                
                # Create user indexes
                cursor.execute(CREATE_INDEX_USER_EMAIL)
                cursor.execute(CREATE_INDEX_USER_NAME)
                cursor.execute(CREATE_INDEX_USER_CREATED_AT)
                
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
                cursor.execute(DROP_USERS_TABLE)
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
                cursor.execute(TRUNCATE_USERS_TABLE)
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
                
                # Count product items
                cursor.execute(COUNT_PRODUCT_ITEMS)
                product_result = cursor.fetchone()
                product_count = product_result['total'] if product_result else 0
                
                # Count users
                cursor.execute(COUNT_USERS)
                user_result = cursor.fetchone()
                user_count = user_result['total'] if user_result else 0
                
                total_count = product_count + user_count
                print(f"📊 Database contains {product_count} products and {user_count} users (total: {total_count})")
                return total_count
        except Exception as e:
            print(f"❌ Error getting record count: {e}")
            return 0
    
    async def seed_database(self, sample_products: Optional[List[dict]] = None, sample_users: Optional[List[dict]] = None) -> bool:
        """Populate database with sample data"""
        if sample_products is None:
            sample_products = SAMPLE_PRODUCTS
        if sample_users is None:
            sample_users = SAMPLE_USERS
        
        try:
            # Clear existing data first
            self.clear_data()
            
            # Create user service and repository
            user_repo = UserRepository()
            user_service = UserService(user_repo)
            
            # Create users first
            user_emails_to_ids = {}
            for user_data in sample_users:
                user_create = UserCreate(**user_data)
                user = await user_service.create_user(user_create)
                user_emails_to_ids[user.email] = user.id
                print(f"✅ Created user: {user.name} ({user.email})")
            
            # Create products with vendor associations
            with self.connection.get_connection() as conn:
                cursor = conn.cursor()
                
                for product_data in sample_products:
                    # Get vendor_id from email
                    vendor_email = product_data.pop('vendor_email')
                    vendor_id = user_emails_to_ids.get(vendor_email)
                    
                    if not vendor_id:
                        print(f"⚠️  Warning: Vendor email {vendor_email} not found, skipping product {product_data['name']}")
                        continue
                    
                    # Create ProductItemCreate instance for validation
                    product_create = ProductItemCreate(**product_data)
                    product = ProductItem(
                        name=product_create.name,
                        description=product_create.description,
                        price=product_create.price,
                        available_quantity=product_create.available_quantity,
                        vendor_id=vendor_id,
                        image_url=product_create.image_url,
                        rating=product_create.rating,
                        specifications=product_create.specifications
                    )
                    
                    # Serialize specifications to JSON string if it exists
                    specifications_json = json.dumps(product.specifications) if product.specifications else None
                    
                    cursor.execute(INSERT_PRODUCT_ITEM, (
                        str(product.id),
                        product.name,
                        product.description,
                        str(product.price),
                        product.available_quantity,
                        str(product.vendor_id),
                        str(product.image_url) if product.image_url else None,
                        product.rating,
                        specifications_json
                    ))
                
                conn.commit()
                print(f"✅ Database seeded with {len(sample_users)} users and {len(sample_products)} products")
                return True
        except Exception as e:
            print(f"❌ Error seeding database: {e}")
            return False
    
    async def reset_database(self) -> bool:
        """Reset database: drop tables, recreate, and seed with sample data"""
        print("🔄 Resetting database...")
        
        # Drop tables
        if not self.drop_tables():
            return False
        
        # Create tables
        if not self.create_tables():
            return False
        
        # Seed with sample data
        if not await self.seed_database():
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
async def populate_database():
    """Populate database with sample data"""
    manager = DatabaseManager()
    return await manager.seed_database()


def clear_database():
    """Clear all data from database"""
    manager = DatabaseManager()
    return manager.clear_data()


async def reset_database():
    """Reset database completely"""
    manager = DatabaseManager()
    return await manager.reset_database()


def get_database_info():
    """Get database information"""
    manager = DatabaseManager()
    count = manager.get_record_count()
    return count
