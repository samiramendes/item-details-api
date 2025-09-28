from decimal import Decimal
from typing import List, Optional
from uuid import UUID

from fastapi import APIRouter, Depends, HTTPException, Query, status

from app.api.user_router import get_current_user
from app.models.product_item import ProductItem, ProductItemCreate, ProductItemUpdate
from app.models.user import User
from app.repositories.product_item_repository import ProductItemRepository
from app.services.product_item_service import ProductItemService

# Dependency injection
product_repository = ProductItemRepository()
product_service = ProductItemService(product_repository)

router = APIRouter(prefix="/products", tags=["products"])


@router.post("/", response_model=ProductItem, status_code=status.HTTP_201_CREATED)
async def create_product_item(
    product: ProductItemCreate, 
    current_user: User = Depends(get_current_user)
):
    """Create a new product item (requires authentication)"""
    try:
        return await product_service.create_product_item(product, current_user.id)
    except ValueError as e:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail="Internal server error")


@router.get("/{product_id}", response_model=ProductItem)
async def get_product_item(product_id: UUID):
    """Get a product item by ID"""
    product = await product_service.get_product_item(product_id)
    if not product:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Product not found")
    return product


@router.get("/", response_model=List[ProductItem])
async def get_all_product_items(
    skip: int = Query(0, ge=0, description="Number of items to skip"),
    limit: int = Query(100, ge=1, le=1000, description="Number of items to return")
):
    """Get all product items with pagination"""
    try:
        return await product_service.get_all_product_items(skip=skip, limit=limit)
    except ValueError as e:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail="Internal server error")


@router.put("/{product_id}", response_model=ProductItem)
async def update_product_item(
    product_id: UUID, 
    product: ProductItemUpdate,
    current_user: User = Depends(get_current_user)
):
    """Update a product item (requires authentication and vendor ownership)"""
    try:
        updated_product = await product_service.update_product_item(product_id, product, current_user.id)
        if not updated_product:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Product not found")
        return updated_product
    except ValueError as e:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail="Internal server error")


@router.delete("/{product_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_product_item(
    product_id: UUID,
    current_user: User = Depends(get_current_user)
):
    """Delete a product item (requires authentication and vendor ownership)"""
    try:
        success = await product_service.delete_product_item(product_id, current_user.id)
        if not success:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Product not found")
    except ValueError as e:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail="Internal server error")


@router.get("/my-products/", response_model=List[ProductItem])
async def get_my_products(
    skip: int = Query(0, ge=0, description="Number of items to skip"),
    limit: int = Query(100, ge=1, le=1000, description="Number of items to return"),
    current_user: User = Depends(get_current_user)
):
    """Get current user's products (requires authentication)"""
    try:
        return await product_service.get_products_by_vendor(current_user.id, skip=skip, limit=limit)
    except ValueError as e:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail="Internal server error")


@router.get("/search/", response_model=List[ProductItem])
async def search_product_items(
    name: Optional[str] = Query(None, description="Search by product name (partial match)"),
    min_price: Optional[Decimal] = Query(None, ge=0, description="Minimum price filter"),
    max_price: Optional[Decimal] = Query(None, ge=0, description="Maximum price filter")
):
    """Search product items by various criteria"""
    try:
        return await product_service.search_product_items(
            name=name,
            min_price=min_price,
            max_price=max_price
        )
    except Exception as e:
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail="Internal server error")
