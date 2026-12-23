"""Inventory model."""
from datetime import datetime
from enum import Enum
from typing import Optional, List

from sqlalchemy import Column, Integer, String, DateTime, Enum as SAEnum, ForeignKey, Text, Float, Boolean, JSON
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func

from app.models.base import BaseModel


class Category(BaseModel):
    """Inventory category model."""

    name = Column(String(100), nullable=False)
    description = Column(Text, nullable=True)
    parent_id = Column(Integer, ForeignKey("category.id"), nullable=True)
    parent = relationship("Category", foreign_keys=[parent_id], remote_side="Category.id", backref="children")
    product_count = Column(Integer, default=0)

    __tablename__ = "category"


class Unit(str, Enum):
    """Unit of measure enumeration."""
    PIECE = "piece"
    PAIR = "pair"
    SET = "set"
    KIT = "kit"
    METER = "meter"
    CENTIMETER = "centimeter"
    MILLIMETER = "millimeter"
    GRAM = "gram"
    KILOGRAM = "kilogram"
    MILLILITER = "milliliter"
    LITER = "liter"
    BOX = "box"
    BOTTLE = "bottle"
    ROLL = "roll"
    PACK = "pack"
    OTHER = "other"


class InventoryItem(BaseModel):
    """Inventory item model."""

    # Basic info
    sku = Column(String(100), unique=True, nullable=False, index=True)
    name = Column(String(255), nullable=False)
    description = Column(Text, nullable=True)

    # Category
    category_id = Column(Integer, ForeignKey("category.id"), nullable=True)
    category = relationship("Category", foreign_keys=[category_id])

    # Supplier info
    supplier_name = Column(String(255), nullable=True)
    supplier_sku = Column(String(100), nullable=True)
    supplier_contact = Column(String(255), nullable=True)

    # Pricing
    cost_price = Column(Float, default=0.0)
    selling_price = Column(Float, default=0.0)
    wholesale_price = Column(Float, nullable=True)
    price_per_unit = Column(Float, nullable=True)
    currency = Column(String(3), default="USD")

    # Units
    unit = Column(SAEnum(Unit), default=Unit.PIECE, nullable=False)
    pack_size = Column(Integer, default=1)

    # Stock tracking
    current_stock = Column(Float, default=0.0)
    reserved_stock = Column(Float, default=0.0)
    available_stock = Column(Float, default=0.0)
    min_stock_level = Column(Float, default=0.0)
    max_stock_level = Column(Float, nullable=True)

    # Reorder settings
    reorder_point = Column(Float, default=0.0)
    reorder_quantity = Column(Float, default=0.0)

    # Barcode/QR
    barcode = Column(String(100), nullable=True, unique=True)
    qr_code_path = Column(String(500), nullable=True)

    # Physical attributes
    weight = Column(Float, nullable=True)
    dimensions = Column(JSON, nullable=True)  # {length, width, height}
    color = Column(String(50), nullable=True)
    size = Column(String(50), nullable=True)

    # Status
    is_active = Column(Boolean, default=True)
    is_service_item = Column(Boolean, default=False)
    is_consumable = Column(Boolean, default=False)

    # Tracking
    track_expiry = Column(Boolean, default=False)
    expiry_date = Column(DateTime(timezone=True), nullable=True)
    batch_number = Column(String(100), nullable=True)
    lot_number = Column(String(100), nullable=True)

    # Images
    image_url = Column(String(500), nullable=True)
    images = Column(JSON, nullable=True)  # [{url, alt}]

    # Location
    warehouse = Column(String(100), nullable=True)
    shelf_location = Column(String(100), nullable=True)

    # Metadata
    last_stock_update = Column(DateTime(timezone=True), nullable=True)
    last_cost_update = Column(DateTime(timezone=True), nullable=True)

    # Relationships
    stock_movements = relationship("StockMovement", back_populates="item", cascade="all, delete-orphan")
    # purchase_orders = relationship("PurchaseOrder", cascade="all, delete-orphan")


class StockMovement(BaseModel):
    """Stock movement model for inventory tracking."""

    item_id = Column(Integer, ForeignKey("inventoryitem.id"), nullable=False)
    item = relationship("InventoryItem", foreign_keys=[item_id], back_populates="stock_movements")

    movement_type = Column(String(50), nullable=False)  # receipt, issue, adjustment, return
    quantity = Column(Float, nullable=False)
    unit_cost = Column(Float, nullable=True)
    total_value = Column(Float, nullable=True)

    reference = Column(String(100), nullable=True)  # PO number, invoice, etc.
    notes = Column(Text, nullable=True)

    # Location
    from_location = Column(String(100), nullable=True)
    to_location = Column(String(100), nullable=True)

    # Stock levels after movement
    stock_after = Column(Float, nullable=True)

    # User tracking
    created_by_id = Column(Integer, ForeignKey("user.id"), nullable=True)
    created_by = relationship("User", foreign_keys=[created_by_id])

    # Related models
    purchase_order_id = Column(Integer, ForeignKey("purchaseorder.id"), nullable=True)
    purchase_order_item_id = Column(Integer, nullable=True)


class PurchaseOrder(BaseModel):
    """Purchase order model for suppliers."""

    number = Column(String(50), unique=True, nullable=False, index=True)
    status = Column(String(50), default="draft")  # draft, sent, received, cancelled

    supplier_id = Column(Integer, nullable=True)
    supplier_name = Column(String(255), nullable=False)
    supplier_contact = Column(String(255), nullable=True)

    # Order details
    order_date = Column(DateTime(timezone=True), default=func.now())
    expected_date = Column(DateTime(timezone=True), nullable=True)
    received_date = Column(DateTime(timezone=True), nullable=True)

    # Items
    items = Column(JSON, nullable=True)  # [{item_id, sku, quantity, unit_price, total}]
    total_items = Column(Integer, default=0)

    # Financials
    subtotal = Column(Float, default=0.0)
    tax_amount = Column(Float, default=0.0)
    shipping_cost = Column(Float, default=0.0)
    other_charges = Column(Float, default=0.0)
    total_amount = Column(Float, default=0.0)

    # Payment
    payment_method = Column(String(50), nullable=True)
    payment_status = Column(String(50), default="not_paid")  # not_paid, partial, paid

    # Notes
    notes = Column(Text, nullable=True)
    terms = Column(Text, nullable=True)

    # Created by
    created_by_id = Column(Integer, ForeignKey("user.id"), nullable=True)
    created_by = relationship("User", foreign_keys=[created_by_id])

    # Relationships
    # items stored as JSON in the items column
    # item = relationship("InventoryItem")