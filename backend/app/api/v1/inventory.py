"""Inventory API routes."""
from typing import Annotated, Optional

from fastapi import APIRouter, Depends, HTTPException, status, Query
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, and_, or_, func

from app.api.deps import get_db, get_current_active_user, check_permission_simple
from app.models.user import User
from app.models.invoice import InvoiceItem
from app.models.inventory import InventoryItem, Category, Unit
from app.schemas.inventory import (
    InventoryItemCreate, InventoryItemUpdate, InventoryItemResponse,
    CategoryCreate, CategoryResponse, UnitCreate, UnitResponse
)
from app.schemas.common import Message, PaginatedResponse

router = APIRouter()


@router.get("/items", response_model=PaginatedResponse[InventoryItemResponse])
async def list_inventory_items(
    db: Annotated[AsyncSession, Depends(get_db)],
    current_user: Annotated[User, Depends(check_permission_simple("inventory:read"))],
    search: Optional[str] = Query(None, description="Search term"),
    category_id: Optional[int] = Query(None, description="Filter by category"),
    low_stock: bool = Query(False, description="Show only low stock items"),
    is_active: Optional[bool] = Query(None, description="Filter by active status"),
    page: int = Query(1, ge=1, description="Page number"),
    page_size: int = Query(50, ge=1, le=100, description="Items per page"),
):
    """List inventory items with filtering and pagination."""
    query = select(InventoryItem)

    if search:
        search_term = f"%{search}%"
        query = query.where(
            or_(
                InventoryItem.name.ilike(search_term),
                InventoryItem.sku.ilike(search_term),
                InventoryItem.barcode.ilike(search_term),
            )
        )

    if category_id:
        query = query.where(InventoryItem.category_id == category_id)
    if is_active is not None:
        query = query.where(InventoryItem.is_active == is_active)

    query = query.order_by(InventoryItem.name)

    if low_stock:
        query = query.where(InventoryItem.available_quantity <= InventoryItem.reorder_level)

    count_query = select(func.count()).select_from(query.subquery())
    total = (await db.execute(count_query)).scalar()

    query = query.offset((page - 1) * page_size).limit(page_size)

    result = await db.execute(query)
    items = result.scalars().all()

    total_pages = (total + page_size - 1) // page_size if total > 0 else 0
    return PaginatedResponse(
        items=items,
        total=total,
        page=page,
        page_size=page_size,
        total_pages=total_pages,
    )


@router.get("/stats", response_model=dict)
async def get_inventory_stats(
    db: Annotated[AsyncSession, Depends(get_db)],
    current_user: Annotated[User, Depends(check_permission_simple("inventory:read"))],
):
    """Get inventory statistics."""
    total_result = await db.execute(select(func.count(InventoryItem.id)))
    total_items = total_result.scalar()

    low_stock_result = await db.execute(
        select(func.count(InventoryItem.id)).where(
            InventoryItem.available_quantity <= InventoryItem.reorder_level
        )
    )
    low_stock_count = low_stock_result.scalar()

    total_value_result = await db.execute(
        select(func.sum(InventoryItem.available_quantity * InventoryItem.unit_cost))
    )
    total_value = total_value_result.scalar() or 0

    category_stats = {}
    result = await db.execute(
        select(InventoryItem.category_id, func.count(InventoryItem.id))
        .where(InventoryItem.is_active == True)
        .group_by(InventoryItem.category_id)
    )
    for row in result.all():
        category_stats[row[0]] = row[1]

    return {
        "total_items": total_items,
        "low_stock_count": low_stock_count,
        "total_inventory_value": float(total_value),
        "category_distribution": category_stats,
    }


@router.post("/items", response_model=InventoryItemResponse, status_code=status.HTTP_201_CREATED)
async def create_inventory_item(
    item_data: InventoryItemCreate,
    db: Annotated[AsyncSession, Depends(get_db)],
    current_user: Annotated[User, Depends(check_permission_simple("inventory:write"))],
):
    """Create a new inventory item."""
    if item_data.sku:
        result = await db.execute(select(InventoryItem).where(InventoryItem.sku == item_data.sku))
        if result.scalar_one_or_none():
            raise HTTPException(status_code=400, detail="Inventory item with this SKU already exists")

    item = InventoryItem(**item_data.model_dump(exclude_unset=True))
    db.add(item)
    await db.commit()
    await db.refresh(item)

    return item


@router.get("/items/{item_id}", response_model=InventoryItemResponse)
async def get_inventory_item(
    item_id: int,
    db: Annotated[AsyncSession, Depends(get_db)],
    current_user: Annotated[User, Depends(check_permission_simple("inventory:read"))],
):
    """Get inventory item by ID."""
    result = await db.execute(select(InventoryItem).where(InventoryItem.id == item_id))
    item = result.scalar_one_or_none()

    if not item:
        raise HTTPException(status_code=404, detail="Inventory item not found")

    return item


@router.patch("/items/{item_id}", response_model=InventoryItemResponse)
async def update_inventory_item(
    item_id: int,
    item_data: InventoryItemUpdate,
    db: Annotated[AsyncSession, Depends(get_db)],
    current_user: Annotated[User, Depends(check_permission_simple("inventory:write"))],
):
    """Update an inventory item."""
    result = await db.execute(select(InventoryItem).where(InventoryItem.id == item_id))
    item = result.scalar_one_or_none()

    if not item:
        raise HTTPException(status_code=404, detail="Inventory item not found")

    update_data = item_data.model_dump(exclude_unset=True)
    for field, value in update_data.items():
        setattr(item, field, value)

    await db.commit()
    await db.refresh(item)

    return item


@router.delete("/items/{item_id}", response_model=Message)
async def delete_inventory_item(
    item_id: int,
    db: Annotated[AsyncSession, Depends(get_db)],
    current_user: Annotated[User, Depends(check_permission_simple("inventory:delete"))],
):
    """Delete an inventory item (soft delete)."""
    result = await db.execute(select(InventoryItem).where(InventoryItem.id == item_id))
    item = result.scalar_one_or_none()

    if not item:
        raise HTTPException(status_code=404, detail="Inventory item not found")

    item.is_active = False
    await db.commit()

    return Message(message="Inventory item deleted successfully")


@router.post("/items/{item_id}/stock", response_model=InventoryItemResponse)
async def adjust_stock(
    item_id: int,
    db: Annotated[AsyncSession, Depends(get_db)],
    current_user: Annotated[User, Depends(check_permission_simple("inventory:write"))],
    adjustment: int,
    reason: Optional[str] = Query(None, description="Reason for adjustment"),
):
    """Adjust inventory stock quantity."""
    result = await db.execute(select(InventoryItem).where(InventoryItem.id == item_id))
    item = result.scalar_one_or_none()

    if not item:
        raise HTTPException(status_code=404, detail="Inventory item not found")

    new_quantity = item.available_quantity + adjustment
    if new_quantity < 0:
        raise HTTPException(status_code=400, detail="Insufficient stock")

    item.available_quantity = new_quantity
    item.total_quantity = (item.total_quantity or item.available_quantity) + adjustment
    item.last_stock_adjustment = func.now()

    await db.commit()
    await db.refresh(item)

    return item


# Categories endpoints
@router.get("/categories", response_model=PaginatedResponse[CategoryResponse])
async def list_categories(
    db: Annotated[AsyncSession, Depends(get_db)],
    current_user: Annotated[User, Depends(check_permission_simple("inventory:read"))],
    page: int = Query(1, ge=1, description="Page number"),
    page_size: int = Query(50, ge=1, le=100, description="Items per page"),
):
    """List all categories with pagination."""
    query = select(Category).order_by(Category.name)

    count_query = select(func.count()).select_from(query.subquery())
    total = (await db.execute(count_query)).scalar()

    query = query.offset((page - 1) * page_size).limit(page_size)

    result = await db.execute(query)
    categories = result.scalars().all()

    total_pages = (total + page_size - 1) // page_size if total > 0 else 0
    return PaginatedResponse(
        items=categories,
        total=total,
        page=page,
        page_size=page_size,
        total_pages=total_pages,
    )


@router.post("/categories", response_model=CategoryResponse, status_code=status.HTTP_201_CREATED)
async def create_category(
    category_data: CategoryCreate,
    db: Annotated[AsyncSession, Depends(get_db)],
    current_user: Annotated[User, Depends(check_permission_simple("inventory:write"))],
):
    """Create a new category."""
    category = Category(**category_data.model_dump(exclude_unset=True))
    db.add(category)
    await db.commit()
    await db.refresh(category)

    return category