"""Services API routes."""
from typing import Annotated, Optional

from fastapi import APIRouter, Depends, HTTPException, status, Query
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, and_, or_, func

from app.api.deps import get_db, get_current_active_user, check_permission_simple
from app.models.service import Service, ServiceStatus, Priority, ServiceItem
from app.models.customer import Customer
from app.models.user import User
from app.schemas.service import (
    ServiceCreate, ServiceUpdate, ServiceResponse,
    ServiceItemCreate, ServiceItemResponse
)
from app.schemas.common import Message, PaginatedResponse

router = APIRouter()


@router.get("/", response_model=PaginatedResponse[ServiceResponse])
async def list_services(
    db: Annotated[AsyncSession, Depends(get_db)],
    current_user: Annotated[User, Depends(check_permission_simple("services:read"))],
    search: Optional[str] = Query(None, description="Search term"),
    status: Optional[str] = Query(None, description="Filter by status"),
    priority: Optional[str] = Query(None, description="Filter by priority"),
    assigned_to: Optional[int] = Query(None, description="Filter by assigned technician"),
    customer_id: Optional[int] = Query(None, description="Filter by customer"),
    due_before: Optional[str] = Query(None, description="Filter by due date before (ISO format)"),
    page: int = Query(1, ge=1, description="Page number"),
    page_size: int = Query(20, ge=1, le=100, description="Items per page"),
):
    """List services with filtering and pagination."""
    query = select(Service).join(Customer)

    if search:
        search_term = f"%{search}%"
        query = query.where(
            or_(
                Service.title.ilike(search_term),
                Service.description.ilike(search_term),
                Customer.company_name.ilike(search_term),
                Customer.first_name.ilike(search_term),
                Customer.last_name.ilike(search_term),
            )
        )

    if status:
        query = query.where(Service.status == status)
    if priority:
        query = query.where(Service.priority == priority)
    if assigned_to:
        query = query.where(Service.assigned_to_id == assigned_to)
    if customer_id:
        query = query.where(Service.customer_id == customer_id)
    if due_before:
        from datetime import datetime
        due_date = datetime.fromisoformat(due_before)
        query = query.where(Service.due_date <= due_date)

    query = query.order_by(Service.scheduled_at.desc().nullslast(), Service.due_date.asc())

    count_query = select(func.count()).select_from(query.subquery())
    total = (await db.execute(count_query)).scalar()

    query = query.offset((page - 1) * page_size).limit(page_size)

    result = await db.execute(query)
    services = result.scalars().all()

    total_pages = (total + page_size - 1) // page_size if total > 0 else 0
    return PaginatedResponse(
        items=services,
        total=total,
        page=page,
        page_size=page_size,
        total_pages=total_pages,
    )


@router.get("/stats", response_model=dict)
async def get_service_stats(
    db: Annotated[AsyncSession, Depends(get_db)],
    current_user: Annotated[User, Depends(check_permission_simple("services:read"))],
):
    """Get service statistics."""
    total_result = await db.execute(select(func.count(Service.id)))
    total = total_result.scalar()

    status_counts = {}
    for status in ServiceStatus:
        count_result = await db.execute(
            select(func.count(Service.id)).where(Service.status == status.value)
        )
        status_counts[status.value] = count_result.scalar()

    priority_counts = {}
    for priority in Priority:
        count_result = await db.execute(
            select(func.count(Service.id)).where(Service.priority == priority.value)
        )
        priority_counts[priority.value] = count_result.scalar()

    pending_result = await db.execute(
        select(func.sum(Service.estimate_amount)).where(
            and_(Service.status == ServiceStatus.SCHEDULED.value, Service.estimate_amount.isnot(None))
        )
    )
    pending_revenue = pending_result.scalar() or 0

    return {
        "total_services": total,
        "status_breakdown": status_counts,
        "priority_breakdown": priority_counts,
        "pending_revenue": float(pending_revenue),
    }


@router.post("/", response_model=ServiceResponse, status_code=status.HTTP_201_CREATED)
async def create_service(
    service_data: ServiceCreate,
    db: Annotated[AsyncSession, Depends(get_db)],
    current_user: Annotated[User, Depends(check_permission_simple("services:write"))],
):
    """Create a new service."""
    # Verify customer exists
    result = await db.execute(select(Customer).where(Customer.id == service_data.customer_id))
    if not result.scalar_one_or_none():
        raise HTTPException(status_code=404, detail="Customer not found")

    service = Service(**service_data.model_dump(exclude_unset=True))
    service.created_by_id = current_user.id

    db.add(service)
    await db.commit()
    await db.refresh(service)

    return service


@router.get("/{service_id}", response_model=ServiceResponse)
async def get_service(
    service_id: int,
    db: Annotated[AsyncSession, Depends(get_db)],
    current_user: Annotated[User, Depends(check_permission_simple("services:read"))],
):
    """Get service by ID."""
    result = await db.execute(select(Service).where(Service.id == service_id))
    service = result.scalar_one_or_none()

    if not service:
        raise HTTPException(status_code=404, detail="Service not found")

    return service


@router.patch("/{service_id}", response_model=ServiceResponse)
async def update_service(
    service_id: int,
    service_data: ServiceUpdate,
    db: Annotated[AsyncSession, Depends(get_db)],
    current_user: Annotated[User, Depends(check_permission_simple("services:write"))],
):
    """Update a service."""
    result = await db.execute(select(Service).where(Service.id == service_id))
    service = result.scalar_one_or_none()

    if not service:
        raise HTTPException(status_code=404, detail="Service not found")

    update_data = service_data.model_dump(exclude_unset=True)
    for field, value in update_data.items():
        setattr(service, field, value)

    service.updated_by_id = current_user.id
    await db.commit()
    await db.refresh(service)

    return service


@router.delete("/{service_id}", response_model=Message)
async def delete_service(
    service_id: int,
    db: Annotated[AsyncSession, Depends(get_db)],
    current_user: Annotated[User, Depends(check_permission_simple("services:delete"))],
):
    """Delete a service (soft delete)."""
    result = await db.execute(select(Service).where(Service.id == service_id))
    service = result.scalar_one_or_none()

    if not service:
        raise HTTPException(status_code=404, detail="Service not found")

    service.is_active = False
    await db.commit()

    return Message(message="Service deleted successfully")


@router.post("/{service_id}/items", response_model=ServiceItemResponse)
async def add_service_item(
    service_id: int,
    item_data: ServiceItemCreate,
    db: Annotated[AsyncSession, Depends(get_db)],
    current_user: Annotated[User, Depends(check_permission_simple("services:write"))],
):
    """Add an item to a service."""
    from app.models.service import ServiceItem

    # Verify service exists
    result = await db.execute(select(Service).where(Service.id == service_id))
    service = result.scalar_one_or_none()
    if not service:
        raise HTTPException(status_code=404, detail="Service not found")

    item = ServiceItem(**item_data.model_dump(exclude_unset=True))
    item.service_id = service_id

    db.add(item)
    await db.commit()
    await db.refresh(item)

    return item


@router.patch("/{service_id}/status", response_model=ServiceResponse)
async def update_service_status(
    service_id: int,
    status: str,
    db: Annotated[AsyncSession, Depends(get_db)],
    current_user: Annotated[User, Depends(check_permission_simple("services:write"))],
):
    """Update service status."""
    result = await db.execute(select(Service).where(Service.id == service_id))
    service = result.scalar_one_or_none()

    if not service:
        raise HTTPException(status_code=404, detail="Service not found")

    from app.models.service import ServiceStatus
    try:
        ServiceStatus(status)
    except ValueError:
        raise HTTPException(status_code=400, detail=f"Invalid status. Must be one of: {[s.value for s in ServiceStatus]}")

    old_status = service.status
    service.status = status
    service.updated_by_id = current_user.id

    # Track timing
    from datetime import datetime
    if status == "in_progress" and not service.started_at:
        service.started_at = datetime.utcnow()
    elif status == "completed" and not service.completed_at:
        service.completed_at = datetime.utcnow()

    await db.commit()
    await db.refresh(service)

    return service