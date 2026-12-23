"""Leads API routes."""
from typing import Annotated, Optional

from fastapi import APIRouter, Depends, HTTPException, status, Query
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, and_, or_, func

from app.api.deps import get_db, get_current_active_user, check_permission_simple
from app.models.lead import Lead, LeadStatus, LeadSource, LeadPriority, Activity
from app.models.user import User
from app.schemas.lead import (
    LeadCreate, LeadUpdate, LeadResponse, LeadStatusUpdate, LeadFilters
)
from app.schemas.common import Message, PaginationParams, PaginatedResponse
from app.services.lead_service import create_lead, update_lead, get_lead

router = APIRouter()


@router.get("/", response_model=PaginatedResponse[LeadResponse])
async def list_leads(
    db: Annotated[AsyncSession, Depends(get_db)],
    current_user: Annotated[User, Depends(check_permission_simple("leads:read"))],
    search: Optional[str] = Query(None, description="Search term"),
    status: Optional[str] = Query(None, description="Filter by status"),
    source: Optional[str] = Query(None, description="Filter by source"),
    priority: Optional[str] = Query(None, description="Filter by priority"),
    assigned_to: Optional[int] = Query(None, description="Filter by assigned user"),
    is_active: Optional[bool] = Query(None, description="Filter by active status"),
    page: int = Query(1, ge=1, description="Page number"),
    page_size: int = Query(20, ge=1, le=100, description="Items per page"),
):
    """List leads with filtering and pagination."""
    query = select(Lead)

    # Apply filters
    if search:
        search_term = f"%{search}%"
        query = query.where(
            or_(
                Lead.first_name.ilike(search_term),
                Lead.last_name.ilike(search_term),
                Lead.email.ilike(search_term),
                Lead.company_name.ilike(search_term),
            )
        )

    if status:
        query = query.where(Lead.status == status)

    if source:
        query = query.where(Lead.source == source)

    if priority:
        query = query.where(Lead.priority == priority)

    if assigned_to:
        query = query.where(Lead.assigned_to_id == assigned_to)

    if is_active is not None:
        query = query.where(Lead.is_active == is_active)

    # Sorting
    query = query.order_by(Lead.created_at.desc())

    # Count
    count_query = select(func.count()).select_from(query.subquery())
    total = (await db.execute(count_query)).scalar()

    # Pagination
    query = query.offset((page - 1) * page_size).limit(page_size)

    # Execute
    result = await db.execute(query)
    leads = result.scalars().all()

    total_pages = (total + page_size - 1) // page_size if total > 0 else 0
    return PaginatedResponse(
        items=leads,
        total=total,
        page=page,
        page_size=page_size,
        total_pages=total_pages,
    )


@router.get("/stats", response_model=dict)
async def get_lead_stats(
    db: Annotated[AsyncSession, Depends(get_db)],
    current_user: Annotated[User, Depends(check_permission_simple("leads:read"))],
):
    """Get lead statistics."""
    # Total leads
    total_result = await db.execute(select(func.count(Lead.id)))
    total = total_result.scalar()

    # Leads by status
    status_result = await db.execute(
        select(Lead.status, func.count(Lead.id)).group_by(Lead.status)
    )
    status_stats = {str(row[0]): row[1] for row in status_result.all()}

    # Recent leads
    from datetime import datetime, timedelta, timezone
    month_ago = datetime.now(timezone.utc) - timedelta(days=30)
    recent_result = await db.execute(
        select(func.count(Lead.id)).where(Lead.created_at >= month_ago)
    )
    recent_count = recent_result.scalar()

    return {
        "total_leads": total,
        "status_distribution": status_stats,
        "recent_30_days": recent_count,
    }


@router.post("/", response_model=LeadResponse, status_code=status.HTTP_201_CREATED)
async def create_new_lead(
    lead_data: LeadCreate,
    db: Annotated[AsyncSession, Depends(get_db)],
    current_user: Annotated[User, Depends(check_permission_simple("leads:write"))],
):
    """Create a new lead."""
    # Check duplicate email
    if lead_data.email:
        result = await db.execute(select(Lead).where(Lead.email == lead_data.email))
        if result.scalar_one_or_none():
            raise HTTPException(status_code=400, detail="Lead with this email already exists")

    # Create lead
    lead = Lead(**lead_data.model_dump(exclude_unset=True))
    lead.created_by_id = current_user.id

    db.add(lead)
    await db.commit()
    await db.refresh(lead)

    return lead


@router.get("/{lead_id}", response_model=LeadResponse)
async def get_lead(
    lead_id: int,
    db: Annotated[AsyncSession, Depends(get_db)],
    current_user: Annotated[User, Depends(check_permission_simple("leads:read"))],
):
    """Get lead by ID."""
    result = await db.execute(select(Lead).where(Lead.id == lead_id))
    lead = result.scalar_one_or_none()

    if not lead:
        raise HTTPException(status_code=404, detail="Lead not found")

    return lead


@router.patch("/{lead_id}", response_model=LeadResponse)
async def update_lead_endpoint(
    lead_id: int,
    lead_data: LeadUpdate,
    db: Annotated[AsyncSession, Depends(get_db)],
    current_user: Annotated[User, Depends(check_permission_simple("leads:write"))],
):
    """Update a lead."""
    result = await db.execute(select(Lead).where(Lead.id == lead_id))
    lead = result.scalar_one_or_none()

    if not lead:
        raise HTTPException(status_code=404, detail="Lead not found")

    # Update fields
    update_data = lead_data.model_dump(exclude_unset=True)
    for field, value in update_data.items():
        setattr(lead, field, value)

    lead.updated_by_id = current_user.id
    await db.commit()
    await db.refresh(lead)

    return lead


@router.patch("/{lead_id}/status", response_model=LeadResponse)
async def update_lead_status(
    lead_id: int,
    status_data: LeadStatusUpdate,
    db: Annotated[AsyncSession, Depends(get_db)],
    current_user: Annotated[User, Depends(check_permission_simple("leads:write"))],
):
    """Update lead status."""
    result = await db.execute(select(Lead).where(Lead.id == lead_id))
    lead = result.scalar_one_or_none()

    if not lead:
        raise HTTPException(status_code=404, detail="Lead not found")

    lead.status = status_data.status
    lead.notes = f"{lead.notes or ''}\nStatus: {status_data.status}"
    lead.updated_by_id = current_user.id

    await db.commit()
    await db.refresh(lead)

    return lead


@router.delete("/{lead_id}", response_model=Message)
async def delete_lead(
    lead_id: int,
    db: Annotated[AsyncSession, Depends(get_db)],
    current_user: Annotated[User, Depends(check_permission_simple("leads:delete"))],
):
    """Delete a lead (soft delete)."""
    result = await db.execute(select(Lead).where(Lead.id == lead_id))
    lead = result.scalar_one_or_none()

    if not lead:
        raise HTTPException(status_code=404, detail="Lead not found")

    lead.is_active = False
    lead.updated_by_id = current_user.id
    await db.commit()

    return Message(message="Lead deleted successfully")


@router.post("/{lead_id}/activities", response_model=dict)
async def add_lead_activity(
    lead_id: int,
    db: Annotated[AsyncSession, Depends(get_db)],
    current_user: Annotated[User, Depends(check_permission_simple("leads:write"))],
    activity_type: str,
    title: str,
    description: str = "",
    is_completed: bool = False,
):
    """Add activity to lead."""
    result = await db.execute(select(Lead).where(Lead.id == lead_id))
    lead = result.scalar_one_or_none()

    if not lead:
        raise HTTPException(status_code=404, detail="Lead not found")

    activity = Activity(
        lead_id=lead_id,
        activity_type=activity_type,
        title=title,
        description=description,
        is_completed=is_completed,
        created_by_id=current_user.id,
    )

    db.add(activity)
    await db.commit()
    await db.refresh(activity)

    return activity