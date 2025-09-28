from typing import List, Optional, Dict, Any
from uuid import UUID
from decimal import Decimal
import sqlite3
import json

from app.models.product_item import ProductItem, ProductItemCreate, ProductItemUpdate
from app.repositories.base_repository import BaseRepository
from app.database.connection import db_connection
from app.database.sql_statements import (
    INSERT_PRODUCT_ITEM,
    SELECT_PRODUCT_BY_ID,
    SELECT_ALL_PRODUCTS,
    UPDATE_PRODUCT_ITEM,
    DELETE_PRODUCT_ITEM,
    SEARCH_PRODUCTS_COMBINED,
    SELECT_PRODUCTS_BY_VENDOR
)


class ProductItemRepository(BaseRepository[ProductItem]):
    """Repository for ProductItem entity following Repository pattern"""
    
    def _row_to_product_item(self, row: sqlite3.Row) -> ProductItem:
        """Convert database row to ProductItem model"""
        # Parse specifications JSON if it exists
        specifications = None
        if row['specifications']:
            try:
                specifications = json.loads(row['specifications'])
            except (json.JSONDecodeError, TypeError):
                specifications = None
        
        return ProductItem(
            id=UUID(row['id']),
            name=row['name'],
            description=row['description'],
            price=Decimal(row['price']),
            available_quantity=row['available_quantity'],
            vendor_id=UUID(row['vendor_id']),
            image_url=row['image_url'],
            rating=row['rating'],
            specifications=specifications
        )
    
    async def create(self, entity: ProductItemCreate, vendor_id: UUID) -> ProductItem:
        """Create a new ProductItem"""
        product_item = ProductItem(
            name=entity.name,
            description=entity.description,
            price=entity.price,
            available_quantity=entity.available_quantity,
            vendor_id=vendor_id,
            image_url=entity.image_url,
            rating=entity.rating,
            specifications=entity.specifications
        )
        
        with db_connection.get_connection() as conn:
            cursor = conn.cursor()
            # Serialize specifications to JSON string if it exists
            specifications_json = json.dumps(product_item.specifications) if product_item.specifications else None
            
            cursor.execute(INSERT_PRODUCT_ITEM, (
                str(product_item.id),
                product_item.name,
                product_item.description,
                str(product_item.price),
                product_item.available_quantity,
                str(product_item.vendor_id),
                str(product_item.image_url) if product_item.image_url else None,
                product_item.rating,
                specifications_json
            ))
            conn.commit()
        
        return product_item
    
    async def get_by_id(self, entity_id: UUID) -> Optional[ProductItem]:
        """Get ProductItem by ID"""
        with db_connection.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute(SELECT_PRODUCT_BY_ID, (str(entity_id),))
            row = cursor.fetchone()
            
            if row:
                return self._row_to_product_item(row)
            return None
    
    async def get_all(self, skip: int = 0, limit: int = 100) -> List[ProductItem]:
        """Get all ProductItems with pagination"""
        with db_connection.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute(SELECT_ALL_PRODUCTS, (limit, skip))
            rows = cursor.fetchall()
            
            return [self._row_to_product_item(row) for row in rows]
    
    async def update(self, entity_id: UUID, entity: ProductItemUpdate) -> Optional[ProductItem]:
        """Update a ProductItem"""
        # Get existing item
        existing_item = await self.get_by_id(entity_id)
        if not existing_item:
            return None
        
        # Update only provided fields
        update_data = entity.dict(exclude_unset=True)
        if not update_data:
            return existing_item
        
        # Build dynamic update query
        set_clauses = []
        values = []
        
        for field, value in update_data.items():
            if field == 'price':
                set_clauses.append(f"{field} = ?")
                values.append(str(value))
            elif field == 'image_url':
                set_clauses.append(f"{field} = ?")
                values.append(str(value) if value else None)
            elif field == 'specifications':
                set_clauses.append(f"{field} = ?")
                values.append(json.dumps(value) if value else None)
            else:
                set_clauses.append(f"{field} = ?")
                values.append(value)
        
        values.append(str(entity_id))
        
        with db_connection.get_connection() as conn:
            cursor = conn.cursor()
            update_query = UPDATE_PRODUCT_ITEM.format(set_clauses=', '.join(set_clauses))
            cursor.execute(update_query, values)
            conn.commit()
            
            if cursor.rowcount > 0:
                return await self.get_by_id(entity_id)
            return None
    
    async def delete(self, entity_id: UUID) -> bool:
        """Delete a ProductItem"""
        with db_connection.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute(DELETE_PRODUCT_ITEM, (str(entity_id),))
            conn.commit()
            return cursor.rowcount > 0
    
    async def get_by_vendor(self, vendor_id: UUID, skip: int = 0, limit: int = 100) -> List[ProductItem]:
        """Get all ProductItems by vendor with pagination"""
        with db_connection.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute(SELECT_PRODUCTS_BY_VENDOR, (str(vendor_id), limit, skip))
            rows = cursor.fetchall()
            
            return [self._row_to_product_item(row) for row in rows]
