from uuid import UUID, uuid4
from pydantic import BaseModel, Field, field_validator
from typing import Optional
from decimal import Decimal


class ProductItemBase(BaseModel):
    """Base model for ProductItem with common fields"""
    name: str = Field(..., min_length=1, max_length=255, description="Product name")
    description: Optional[str] = Field(None, max_length=1000, description="Product description")
    price: Decimal = Field(..., gt=0, description="Product price")
    available_quantity: int = Field(..., ge=0, description="Available quantity in stock")

    @field_validator('name')
    @classmethod
    def validate_name(cls, v):
        if not v or not v.strip():
            raise ValueError('Name cannot be empty or only whitespace')
        return v.strip()

    @field_validator('description')
    @classmethod
    def validate_description(cls, v):
        if v is not None and not v.strip():
            return None
        return v.strip() if v else None


class ProductItemCreate(ProductItemBase):
    """Model for creating a new ProductItem"""
    pass


class ProductItemUpdate(BaseModel):
    """Model for updating a ProductItem (all fields optional)"""
    name: Optional[str] = Field(None, min_length=1, max_length=255)
    description: Optional[str] = Field(None, max_length=1000)
    price: Optional[Decimal] = Field(None, gt=0)
    available_quantity: Optional[int] = Field(None, ge=0)

    @field_validator('name')
    @classmethod
    def validate_name(cls, v):
        if v is not None and (not v or not v.strip()):
            raise ValueError('Name cannot be empty or only whitespace')
        return v.strip() if v else None

    @field_validator('description')
    @classmethod
    def validate_description(cls, v):
        if v is not None and not v.strip():
            return None
        return v.strip() if v else None


class ProductItem(ProductItemBase):
    """Complete ProductItem model with ID"""
    id: UUID = Field(default_factory=uuid4, description="Unique identifier")

    model_config = {
        "from_attributes": True,
        "json_encoders": {
            UUID: str,
            Decimal: str
        }
    }
