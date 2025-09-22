from typing import List, Optional
from uuid import UUID
from decimal import Decimal

from app.models.product_item import ProductItem, ProductItemCreate, ProductItemUpdate
from app.repositories.product_item_repository import ProductItemRepository


class ProductItemService:
    """Service layer for ProductItem business logic following SOLID principles"""
    
    def __init__(self, repository: ProductItemRepository):
        self.repository = repository
    
    async def create_product_item(self, product_data: ProductItemCreate) -> ProductItem:
        """Create a new product item with business validation"""
        # Business logic validation
        if product_data.price <= 0:
            raise ValueError("Price must be greater than zero")
        
        if product_data.available_quantity < 0:
            raise ValueError("Available quantity cannot be negative")
        
        # Check if product with same name already exists (business rule)
        existing_products = await self.repository.get_all()
        for product in existing_products:
            if product.name.lower() == product_data.name.lower():
                raise ValueError("Product with this name already exists")
        
        return await self.repository.create(product_data)
    
    async def get_product_item(self, product_id: UUID) -> Optional[ProductItem]:
        """Get a product item by ID"""
        return await self.repository.get_by_id(product_id)
    
    async def get_all_product_items(self, skip: int = 0, limit: int = 100) -> List[ProductItem]:
        """Get all product items with pagination"""
        if skip < 0:
            raise ValueError("Skip must be non-negative")
        if limit <= 0 or limit > 1000:
            raise ValueError("Limit must be between 1 and 1000")
        
        return await self.repository.get_all(skip=skip, limit=limit)
    
    async def update_product_item(self, product_id: UUID, product_data: ProductItemUpdate) -> Optional[ProductItem]:
        """Update a product item with business validation"""
        # Check if product exists
        existing_product = await self.repository.get_by_id(product_id)
        if not existing_product:
            return None
        
        # Business logic validation for updates
        if product_data.price is not None and product_data.price <= 0:
            raise ValueError("Price must be greater than zero")
        
        if product_data.available_quantity is not None and product_data.available_quantity < 0:
            raise ValueError("Available quantity cannot be negative")
        
        # Check for duplicate name if name is being updated
        if product_data.name is not None:
            existing_products = await self.repository.get_all()
            for product in existing_products:
                if (product.id != product_id and 
                    product.name.lower() == product_data.name.lower()):
                    raise ValueError("Product with this name already exists")
        
        return await self.repository.update(product_id, product_data)
    
    async def delete_product_item(self, product_id: UUID) -> bool:
        """Delete a product item"""
        return await self.repository.delete(product_id)
    
    async def search_product_items(self, name: Optional[str] = None, 
                                 min_price: Optional[Decimal] = None,
                                 max_price: Optional[Decimal] = None) -> List[ProductItem]:
        """Search product items by various criteria (business logic)"""
        all_products = await self.repository.get_all()
        
        filtered_products = []
        for product in all_products:
            # Filter by name (case-insensitive partial match)
            if name and name.lower() not in product.name.lower():
                continue
            
            # Filter by price range
            if min_price is not None and product.price < min_price:
                continue
            if max_price is not None and product.price > max_price:
                continue
            
            filtered_products.append(product)
        
        return filtered_products
