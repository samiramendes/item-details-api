#!/usr/bin/env python3
"""
Database population script for ProductItem API
This script populates the database with sample data
"""

import sys
import os

# Add the project root to Python path
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from app.database.db_manager import DatabaseManager, populate_database, get_database_info


async def main():
    """Main function to populate the database"""
    print("🌱 ProductItem API - Database Population Script")
    print("=" * 50)
    
    # Check if database already has data
    manager = DatabaseManager()
    current_counts = manager.get_record_count()
    
    if current_counts > 0:
        print(f"⚠️  Database already contains {current_counts} records")
        response = input("Do you want to clear existing data and repopulate? (y/N): ").strip().lower()
        
        if response not in ['y', 'yes']:
            print("❌ Operation cancelled")
            return False
        
        # Clear existing data
        if not manager.clear_data():
            print("❌ Failed to clear existing data")
            return False
    
    # Populate database
    print("🌱 Populating database with sample data...")
    success = await manager.seed_database()
    
    if success:
        # Show final count
        final_count = manager.get_record_count()
        print(f"✅ Database populated successfully with {final_count} products")
        
        # Show sample of inserted data
        print("\n📋 Sample of inserted data:")
        try:
            from app.services.product_item_service import ProductItemService
            from app.repositories.product_item_repository import ProductItemRepository
            from app.services.user_service import UserService
            from app.repositories.user_repository import UserRepository
            
            # Show sample users
            print("\n👥 Sample users:")
            user_repo = UserRepository()
            user_service = UserService(user_repo)
            users = await user_service.get_all_users(skip=0, limit=2)
            for i, user in enumerate(users, 1):
                print(f"  {i}. {user.name} ({user.email})")
            
            # Show sample products
            print("\n📦 Sample products:")
            product_repo = ProductItemRepository()
            product_service = ProductItemService(product_repo)
            products = await product_service.get_all_product_items(skip=0, limit=3)
            for i, product in enumerate(products, 1):
                print(f"  {i}. {product.name} - ${product.price} (Qty: {product.available_quantity})")
                
        except Exception as e:
            print(f"  (Could not display sample data: {e})")
        
        print("\n🔐 Login credentials for testing:")
        print("  Vendor 1: vendor1@techvendor.com / TechVendor123")
        print("  Vendor 2: vendor2@electronicsplus.com / ElectronicsPlus123")
        
        print("\n🚀 You can now start the API server with: python run.py")
        return True
    else:
        print("❌ Failed to populate database")
        return False


if __name__ == "__main__":
    import asyncio
    
    try:
        # Run the async function
        asyncio.run(main())
    except KeyboardInterrupt:
        print("\n❌ Operation cancelled by user")
    except Exception as e:
        print(f"❌ Unexpected error: {e}")
        sys.exit(1)