"""Lead service."""
from datetime import datetime, timedelta, timezone
from typing import Optional, List
from uuid import UUID

from fastapi import HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, and_, or_, func, select

from app.config import get_settings
from app.database import AsyncSessionLocal
from app.models.lead import Lead, LeadStatus, LeadSource, LeadPriority, Activity, Attachment
from app.models.user import User
from app.schemas.lead import (
    LeadCreate, LeadUpdate, LeadResponse, LeadStatusUpdate,
    LeadFilters, LeadSorting
)
from app.schemas.common import PaginationParams, PaginatedResponse, Message


async def get_leads(
    db: AsyncSession,
    filters: LeadFilters = None,
    sorting: LeadSorting = None,
    pagination: PaginationParams = PaginationParams(),
) -> PaginatedResponse[LeadResponse]:
    """Get leads with filtering and pagination."""
    query = select(Lead)

    # Apply filters
    if filters:
        if filters.search:
            search_term = f"%{filters.search}%"
            query = query.where(
                or_(
                    Lead.first_name.ilike(search_term),
                    Lead.last_name.ilike(search_term),
                    Lead.email.ilike(search_term),
                    Lead.company_name.ilike(search_term),
                    Lead.tags.contains([filters.search]) if hasattr(Lead.tags, 'contains') else False
                )
            )

        if filters.status:
            query = query.where(Lead.status == filters.status)

        if filters.source:
            query = query.where(Lead.source == filters.source)

        if filters.priority:
            query = query.where(Lead.priority == filters.priority)

        if filters.assigned_to:
            query = query.where(Lead.assigned_to_id == filters.assigned_to)

        if filters.is_active is not None:
            query = query.where(Lead.is_active == filters.is_active)

    # Apply sorting
    if sorting:
        sort_field = getattr(Lead, sorting.sort_by, Lead.created_at)
        if sorting.sort_order == "desc":
            query = query.order_by(sort_field.desc())
        else:
            query = query.order_by(sort_field.asc())
    else:
        query = query.order_by(Lead.created_at.desc())

    # Get total count
    count_query = select(func.count()).select_from(query.subquery())
    total_result = await db.execute(count_query)
    total = total_result.scalar()

    # Apply pagination
    query = query.offset(pagination.offset).limit(pagination.page_size)

    # Execute query
    result = await db.execute(query)
    leads = result.scalars().unique().all()

    return PaginatedResponse(
        items=leads,
        total=total,
        page=pagination.page,
        page_size=pagination.page_size,
    )


async def get_lead(lead_id: int, db: AsyncSession) -> Optional[Lead]:
    """Get lead by ID."""
    result = await db.execute(select(Lead).where(Lead.id == lead_id))
    return result.scalar_one_or_none()


async def create_lead(lead_data: LeadCreate, db: AsyncSession, created_by: User) -> Lead:
    """Create a new lead."""
    # Check for duplicate email
    if lead_data.email:
        result = await db.execute(select(Lead).where(Lead.email == lead_data.email))
        if result.scalar_one_or_none():
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Lead with this email already exists",
            )

    # Check for duplicate phone
    if lead_data.phone:
        result = await db.execute(select(Lead).where(Lead.phone == lead_data.phone))
        if result.scalar_one_or_none():
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Lead with this phone already exists",
            )

    # Create lead
    lead = Lead(
        **lead_data.model_dump(exclude_unset=True),
        created_by_id=created_by.id,
    )

    db.add(lead)
    await db.commit()
    await db.refresh(lead)

    return lead


async def update_lead(
    lead_id: int, lead_data: LeadUpdate, db: AsyncSession, updated_by: User
) -> Optional[Lead]:
    """Update a lead."""
    lead = await get_lead(lead_id, db)
    if not lead:
        return None

    # Check for duplicate email if being updated
    if lead_data.email and lead_data.email != lead.email:
        result = await db.execute(select(Lead).where(and_(Lead.email == lead_data.email, Lead.id != lead_id)))
        if result.scalar_one_or_none():
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Lead with this email already exists",
            )

    # Check for duplicate phone if being updated
    if lead_data.phone and lead_data.phone != lead.phone:
        result = await db.execute(select(Lead).where(and_(Lead.phone == lead_data.phone, Lead.id != lead_id)))
        if result.scalar_one_or_none():
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Lead with this phone already exists",
            )

    # Update lead fields
    update_data = lead_data.model_dump(exclude_unset=True, exclude={"id"})
    for field, value in update_data.items():
        setattr(lead, field, value)

    lead.updated_by_id = updated_by.id
    await db.commit()
    await db.refresh(lead)

    return lead


async def update_lead_status(
    lead_id: int, status_data: LeadStatusUpdate, db: AsyncSession, updated_by: User
) -> Optional[Lead]:
    """Update lead status."""
    lead = await get_lead(lead_id, db)
    if not lead:
        return None

    lead.status = status_data.status
    lead.notes = f"{lead.notes or ''}\nStatus updated to {status_data.status} at {datetime.now().isoformat()} by {updated_by.username}" if lead.notes else f"Status updated to {status_data.status} at {datetime.now().isoformat()}"
    lead.updated_by_id = updated_by.id

    # Set timestamps based on status
    if status_data.status == LeadStatus.CLOSED_WON:
        lead.won_at = datetime.now(timezone.utc)
    elif status_data.status == LeadStatus.CLOSED_LOST:
        lead.lost_at = datetime.now(timezone.utc)

    await db.commit()
    await db.refresh(lead)

    return lead


async def add_lead_activity(
    lead_id: int, activity_data, db: AsyncSession, created_by: User
) -> Activity:
    """Add activity to lead."""
    lead = await get_lead(lead_id, db)
    if not lead:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Lead not found",
        )

    # Update lead's last contact date
    lead.last_contact_date = datetime.now(timezone.utc)
    await db.commit()

    activity = Activity(
        lead_id=lead_id,
        activity_type=activity_data.activity_type,
        title=activity_data.title,
        description=activity_data.description,
        scheduled_at=activity_data.scheduled_at,
        outcome=activity_data.outcome,
        is_completed=activity_data.is_completed,
        created_by_id=created_by.id,
    )

    db.add(activity)
    await db.commit()
    await db.refresh(activity)

    return activity


async def add_lead_attachment(
    lead_id: int, filename: str, file_path: str, mime_type: str = None,
    db: AsyncSession = None, uploaded_by: User = None
) -> Attachment:
    """Add attachment to lead."""
    lead = await get_lead(lead_id, db)
    if not lead:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Lead not found",
        )

    attachment = Attachment(
        lead_id=lead_id,
        filename=filename,
        file_path=file_path,
        mime_type=mime_type,
        uploaded_by_id=uploaded_by.id if uploaded_by else None,
    )

    db.add(attachment)
    await db.commit()
    await db.refresh(attachment)

    return attachment


async def get_lead_stats(db: AsyncSession) -> dict:
    """Get lead statistics."""
    # Total leads
    total_result = await db.execute(select(func.count(Lead.id)))
    total = total_result.scalar()

    # Leads by status
    status_result = await db.execute(
        select(Lead.status, func.count(Lead.id))
        .group_by(Lead.status)
    )
    status_stats = {row[0]: row[1] for row in status_result.all()}

    # Leads by source
    source_result = await db.execute(
        select(Lead.source, func.count(Lead.id))
        .group_by(Lead.source)
    )
    source_stats = {row[0]: row[1] for row in source_result.all()}

    # Leads by priority
    priority_result = await db.execute(
        select(Lead.priority, func.count(Lead.id))
        .group_by(Lead.priority)
    )
    priority_stats = {row[0]: row[1] for row in priority_result.all()}

    # Hot leads
    hot_result = await db.execute(select(func.count(Lead.id)).where(Lead.is_hot_lead == True))
    hot_leads = hot_result.scalar()

    # Qualified leads
    qualified_result = await db.execute(
        select(func.count(Lead.id)).where(Lead.status == LeadStatus.QUALIFIED)
    )
    qualified_count = qualified_result.scalar()

    # Recent leads (this month)
    now = datetime.now(timezone.utc)
    first_of_month = now.replace(day=1, hour=0, minute=0, second=0, microsecond=0)
    recent_result = await db.execute(
        select(func.count(Lead.id)).where(Lead.created_at >= first_of_month)
    )
    recent_count = recent_result.scalar()

    # Leads won this month
    won_result = await db.execute(
        select(func.count(Lead.id)).where(
            and_(Lead.status == LeadStatus.CLOSED_WON, Lead.won_at >= first_of_month)
        )
    )
    won_count = won_result.scalar()

    # Conversion rate
    conversion_rate = (won_count / total * 100) if total > 0 else 0

    return {
        "total_leads": total,
        "status_stats": status_stats,
        "source_stats": source_stats,
        "priority_stats": priority_stats,
        "hot_leads": hot_leads,
        "qualified_leads": qualified_count,
        "recent_leads": recent_count,
        "leads_won_this_month": won_count,
        "conversion_rate": round(conversion_rate, 2),
    }