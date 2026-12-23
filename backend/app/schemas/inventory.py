"""Inventory schemas."""
from datetime import datetime
from typing import Optional, List, Any, Dict

from pydantic import BaseModel, Field


class CategoryBase(BaseModel):
    """Base category schema."""
    name: str = Field(..., max_length=100)
    description: Optional[str] = Field(None)


class CategoryCreate(CategoryBase):
    """Schema for creating a category."""
    parent_id: Optional[int] = None


class CategoryResponse(BaseModel):
    """Schema for category response."""
    id: int
    name: str
    description: Optional[str] = None
    parent_id: Optional[int] = None
    product_count: int
    created_at: datetime
    updated_at: Optional[datetime] = None

    class Config:
        from_attributes = True


class UnitBase(BaseModel):
    """Base unit schema."""
    name: str = Field(..., max_length=50)
    abbreviation: Optional[str] = Field(None, max_length=10)


class UnitCreate(UnitBase):
    """Schema for creating a unit."""
    pass


class UnitResponse(BaseModel):
    """Schema for unit response."""
    name: str
    abbreviation: Optional[str] = None

    class Config:
        from_attributes = True


class InventoryItemBase(BaseModel):
    """Base inventory item schema."""
    sku: str = Field(..., max_length=100)
    name: str = Field(..., max_length=255)
    description: Optional[str] = Field(None)
    category_id: Optional[int] = None
    supplier_name: Optional[str] = Field(None, max_length=255)
    supplier_sku: Optional[str] = Field(None, max_length=100)
    supplier_contact: Optional[str] = Field(None, max_length=255)
    cost_price: float = Field(default=0.0, ge=0)
    selling_price: float = Field(default=0.0, ge=0)
    wholesale_price: Optional[float] = Field(None, ge=0)
    price_per_unit: Optional[float] = Field(None, ge=0)
    currency: str = Field(default="USD", max_length=3)
    unit: str = Field(default="piece", max_length=50)
    pack_size: int = Field(default=1, ge=1)
    current_stock: float = Field(default=0.0, ge=0)
    reserved_stock: float = Field(default=0.0, ge=0)
    available_stock: float = Field(default=0.0, ge=0)
    min_stock_level: float = Field(default=0.0, ge=0)
    max_stock_level: Optional[float] = Field(None, ge=0)
    reorder_point: float = Field(default=0.0, ge=0)
    reorder_quantity: float = Field(default=0.0, ge=0)
    barcode: Optional[str] = Field(None, max_length=100)
    weight: Optional[float] = Field(None, ge=0)
    dimensions: Optional[Dict[str, Any]] = None
    color: Optional[str] = Field(None, max_length=50)
    size: Optional[str] = Field(None, max_length=50)
    is_active: bool = True
    is_service_item: bool = False
    is_consumable: bool = False
    track_expiry: bool = False
    expiry_date: Optional[datetime] = None
    batch_number: Optional[str] = Field(None, max_length=100)
    lot_number: Optional[str] = Field(None, max_length=100)
    image_url: Optional[str] = Field(None, max_length=500)
    images: Optional[List[Dict[str, Any]]] = None
    warehouse: Optional[str] = Field(None, max_length=100)
    shelf_location: Optional[str] = Field(None, max_length=100)


class InventoryItemCreate(InventoryItemBase):
    """Schema for creating an inventory item."""
    pass


class InventoryItemUpdate(BaseModel):
    """Schema for updating an inventory item."""
    sku: Optional[str] = Field(None, max_length=100)
    name: Optional[str] = Field(None, max_length=255)
    description: Optional[str] = Field(None)
    category_id: Optional[int] = None
    supplier_name: Optional[str] = Field(None, max_length=255)
    supplier_sku: Optional[str] = Field(None, max_length=100)
    supplier_contact: Optional[str] = Field(None, max_length=255)
    cost_price: Optional[float] = Field(None, ge=0)
    selling_price: Optional[float] = Field(None, ge=0)
    wholesale_price: Optional[float] = Field(None, ge=0)
    price_per_unit: Optional[float] = Field(None, ge=0)
    currency: Optional[str] = Field(None, max_length=3)
    unit: Optional[str] = Field(None, max_length=50)
    pack_size: Optional[int] = Field(None, ge=1)
    current_stock: Optional[float] = Field(None, ge=0)
    reserved_stock: Optional[float] = Field(None, ge=0)
    available_stock: Optional[float] = Field(None, ge=0)
    min_stock_level: Optional[float] = Field(None, ge=0)
    max_stock_level: Optional[float] = Field(None, ge=0)
    reorder_point: Optional[float] = Field(None, ge=0)
    reorder_quantity: Optional[float] = Field(None, ge=0)
    barcode: Optional[str] = Field(None, max_length=100)
    weight: Optional[float] = Field(None, ge=0)
    dimensions: Optional[Dict[str, Any]] = None
    color: Optional[str] = Field(None, max_length=50)
    size: Optional[str] = Field(None, max_length=50)
    is_active: Optional[bool] = None
    is_service_item: Optional[bool] = None
    is_consumable: Optional[bool] = None
    track_expiry: Optional[bool] = None
    expiry_date: Optional[datetime] = None
    batch_number: Optional[str] = Field(None, max_length=100)
    lot_number: Optional[str] = Field(None, max_length=100)
    image_url: Optional[str] = Field(None, max_length=500)
    images: Optional[List[Dict[str, Any]]] = None
    warehouse: Optional[str] = Field(None, max_length=100)
    shelf_location: Optional[str] = Field(None, max_length=100)


class InventoryItemResponse(BaseModel):
    """Schema for inventory item response."""
    id: int
    sku: str
    name: str
    description: Optional[str] = None
    category_id: Optional[int] = None
    supplier_name: Optional[str] = None
    supplier_sku: Optional[str] = None
    supplier_contact: Optional[str] = None
    cost_price: float
    selling_price: float
    wholesale_price: Optional[float] = None
    price_per_unit: Optional[float] = None
    currency: str
    unit: str
    pack_size: int
    current_stock: float
    reserved_stock: float
    available_stock: float
    min_stock_level: float
    max_stock_level: Optional[float] = None
    reorder_point: float
    reorder_quantity: float
    barcode: Optional[str] = None
    weight: Optional[float] = None
    dimensions: Optional[Dict[str, Any]] = None
    color: Optional[str] = None
    size: Optional[str] = None
    is_active: bool
    is_service_item: bool
    is_consumable: bool
    track_expiry: bool
    expiry_date: Optional[datetime] = None
    batch_number: Optional[str] = None
    lot_number: Optional[str] = None
    image_url: Optional[str] = None
    images: Optional[List[Dict[str, Any]]] = None
    warehouse: Optional[str] = None
    shelf_location: Optional[str] = None
    last_stock_update: Optional[datetime] = None
    last_cost_update: Optional[datetime] = None
    created_at: datetime
    updated_at: Optional[datetime] = None

    class Config:
        from_attributes = True