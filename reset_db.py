#!/usr/bin/env python3
"""
Database reset script for ProductItem API
This script completely resets the database (drops tables, recreates, and seeds)
"""

import sys
import os

# Add the project root to Python path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from app.database.db_manager import DatabaseManager, reset_database, get_database_info


def main():
    """Main function to reset the database"""
    print("🔄 ProductItem API - Database Reset Script")
    print("=" * 50)
    
    # Check current database state
    manager = DatabaseManager()
    current_count = manager.get_record_count()
    
    if current_count > 0:
        print(f"⚠️  Database currently contains {current_count} records")
        print("⚠️  This action will permanently delete ALL data and recreate the database!")
    else:
        print("ℹ️  Database is currently empty")
        print("ℹ️  This action will recreate the database structure and populate it with sample data")
    
    # Confirm action
    response = input("Do you want to reset the database? (y/N): ").strip().lower()
    
    if response not in ['y', 'yes']:
        print("❌ Operation cancelled")
        return False
    
    # Double confirmation
    confirm = input("Type 'RESET' to confirm: ").strip()
    
    if confirm != 'RESET':
        print("❌ Operation cancelled - confirmation not received")
        return False
    
    # Reset database
    print("🔄 Resetting database...")
    success = reset_database()
    
    if success:
        final_count = manager.get_record_count()
        print(f"✅ Database reset successfully (now contains {final_count} records)")
        print("🚀 You can now start the API server with: python run.py")
        return True
    else:
        print("❌ Failed to reset database")
        return False


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n❌ Operation cancelled by user")
    except Exception as e:
        print(f"❌ Unexpected error: {e}")
        sys.exit(1)
