from typing import List, Optional
from uuid import UUID
from decimal import Decimal
import sqlite3

from app.models.product_item import ProductItem, ProductItemCreate, ProductItemUpdate
from app.repositories.base_repository import BaseRepository
from app.database.connection import db_connection
from app.database.sql_statements import (
    INSERT_PRODUCT_ITEM,
    SELECT_PRODUCT_BY_ID,
    SELECT_ALL_PRODUCTS,
    UPDATE_PRODUCT_ITEM,
    DELETE_PRODUCT_ITEM,
    SEARCH_PRODUCTS_COMBINED
)


class ProductItemRepository(BaseRepository[ProductItem]):
    """Repository for ProductItem entity following Repository pattern"""
    
    def _row_to_product_item(self, row: sqlite3.Row) -> ProductItem:
        """Convert database row to ProductItem model"""
        return ProductItem(
            id=UUID(row['id']),
            name=row['name'],
            description=row['description'],
            price=Decimal(row['price']),
            available_quantity=row['available_quantity']
        )
    
    async def create(self, entity: ProductItemCreate) -> ProductItem:
        """Create a new ProductItem"""
        product_item = ProductItem(
            name=entity.name,
            description=entity.description,
            price=entity.price,
            available_quantity=entity.available_quantity
        )
        
        with db_connection.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute(INSERT_PRODUCT_ITEM, (
                str(product_item.id),
                product_item.name,
                product_item.description,
                str(product_item.price),
                product_item.available_quantity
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
