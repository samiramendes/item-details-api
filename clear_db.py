#!/usr/bin/env python3
"""
Database clearing script for ProductItem API
This script clears all data from the database
"""

import sys
import os

# Add the project root to Python path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from app.database.db_manager import DatabaseManager, clear_database, get_database_info


def main():
    """Main function to clear the database"""
    print("🗑️  ProductItem API - Database Clearing Script")
    print("=" * 50)
    
    # Check current database state
    manager = DatabaseManager()
    current_count = manager.get_record_count()
    
    if current_count == 0:
        print("ℹ️  Database is already empty")
        return True
    
    print(f"⚠️  Database currently contains {current_count} records")
    print("⚠️  This action will permanently delete ALL data from the database!")
    
    # Confirm action
    response = input("Are you sure you want to clear the database? (y/N): ").strip().lower()
    
    if response not in ['y', 'yes']:
        print("❌ Operation cancelled")
        return False
    
    # Double confirmation
    confirm = input("Type 'CLEAR' to confirm: ").strip()
    
    if confirm != 'CLEAR':
        print("❌ Operation cancelled - confirmation not received")
        return False
    
    # Clear database
    print("🗑️  Clearing database...")
    success = clear_database()
    
    if success:
        final_count = manager.get_record_count()
        print(f"✅ Database cleared successfully (now contains {final_count} records)")
        return True
    else:
        print("❌ Failed to clear database")
        return False


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n❌ Operation cancelled by user")
    except Exception as e:
        print(f"❌ Unexpected error: {e}")
        sys.exit(1)
