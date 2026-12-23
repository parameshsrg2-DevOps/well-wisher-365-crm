"""Technicians API routes."""
from typing import Annotated, Optional

from fastapi import APIRouter, Depends, HTTPException, status, Query
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, and_, or_, func

from app.api.deps import get_db, get_current_active_user, check_permission_simple
from app.models.technician import Technician, TechnicianStatus
from app.models.user import User
from app.schemas.technician import (
    TechnicianCreate, TechnicianUpdate, TechnicianResponse,
    TechnicianScheduleCreate, TechnicianScheduleResponse
)
from app.schemas.common import Message, PaginatedResponse

router = APIRouter()


@router.get("/", response_model=PaginatedResponse[TechnicianResponse])
async def list_technicians(
    db: Annotated[AsyncSession, Depends(get_db)],
    current_user: Annotated[User, Depends(check_permission_simple("technicians:read"))],
    search: Optional[str] = Query(None, description="Search term"),
    status: Optional[str] = Query(None, description="Filter by status"),
    is_available: Optional[bool] = Query(None, description="Filter by availability"),
    skill: Optional[str] = Query(None, description="Filter by skill"),
    page: int = Query(1, ge=1, description="Page number"),
    page_size: int = Query(20, ge=1, le=100, description="Items per page"),
):
    """List technicians with filtering and pagination."""
    query = select(Technician)

    if search:
        search_term = f"%{search}%"
        query = query.where(
            or_(
                Technician.first_name.ilike(search_term),
                Technician.last_name.ilike(search_term),
                Technician.email.ilike(search_term),
                Technician.employee_id.ilike(search_term),
            )
        )

    if status:
        query = query.where(Technician.status == status)
    if is_available is not None:
        query = query.where(Technician.is_available == is_available)

    query = query.order_by(Technician.hire_date.desc())

    count_query = select(func.count()).select_from(query.subquery())
    total = (await db.execute(count_query)).scalar()

    query = query.offset((page - 1) * page_size).limit(page_size)

    result = await db.execute(query)
    technicians = result.scalars().all()

    total_pages = (total + page_size - 1) // page_size if total > 0 else 0
    return PaginatedResponse(
        items=technicians,
        total=total,
        page=page,
        page_size=page_size,
        total_pages=total_pages,
    )


@router.get("/stats", response_model=dict)
async def get_technician_stats(
    db: Annotated[AsyncSession, Depends(get_db)],
    current_user: Annotated[User, Depends(check_permission_simple("technicians:read"))],
):
    """Get technician statistics."""
    total_result = await db.execute(select(func.count(Technician.id)))
    total = total_result.scalar()

    available_result = await db.execute(
        select(func.count(Technician.id)).where(Technician.is_available == True)
    )
    available = available_result.scalar()

    status_counts = {}
    for status in TechnicianStatus:
        count_result = await db.execute(
            select(func.count(Technician.id)).where(Technician.status == status.value)
        )
        status_counts[status.value] = count_result.scalar()

    total_jobs_result = await db.execute(select(func.sum(Technician.total_jobs_completed)))
    total_jobs = total_jobs_result.scalar() or 0

    avg_rating_result = await db.execute(select(func.avg(Technician.average_rating)))
    avg_rating = avg_rating_result.scalar() or 0.0

    return {
        "total_technicians": total,
        "available_technicians": available,
        "status_breakdown": status_counts,
        "total_jobs_completed": total_jobs,
        "average_rating": float(avg_rating),
    }


@router.post("/", response_model=TechnicianResponse, status_code=status.HTTP_201_CREATED)
async def create_technician(
        technician_data: TechnicianCreate,
        db: Annotated[AsyncSession, Depends(get_db)],
        current_user: Annotated[User, Depends(check_permission_simple("technicians:write"))],
    ):
    """Create a new technician."""
    if technician_data.email:
        result = await db.execute(select(Technician).where(Technician.email == technician_data.email))
        if result.scalar_one_or_none():
            raise HTTPException(status_code=400, detail="Technician with this email already exists")

    technician = Technician(**technician_data.model_dump(exclude_unset=True))
    db.add(technician)
    await db.commit()
    await db.refresh(technician)

    return technician


@router.get("/{technician_id}", response_model=TechnicianResponse)
async def get_technician(
    technician_id: int,
    db: Annotated[AsyncSession, Depends(get_db)],
    current_user: Annotated[User, Depends(check_permission_simple("technicians:read"))],
):
    """Get technician by ID."""
    result = await db.execute(select(Technician).where(Technician.id == technician_id))
    technician = result.scalar_one_or_none()

    if not technician:
        raise HTTPException(status_code=404, detail="Technician not found")

    return technician


@router.patch("/{technician_id}", response_model=TechnicianResponse)
async def update_technician(
    technician_id: int,
    technician_data: TechnicianUpdate,
    db: Annotated[AsyncSession, Depends(get_db)],
    current_user: Annotated[User, Depends(check_permission_simple("technicians:write"))],
):
    """Update a technician."""
    result = await db.execute(select(Technician).where(Technician.id == technician_id))
    technician = result.scalar_one_or_none()

    if not technician:
        raise HTTPException(status_code=404, detail="Technician not found")

    update_data = technician_data.model_dump(exclude_unset=True)
    for field, value in update_data.items():
        setattr(technician, field, value)

    await db.commit()
    await db.refresh(technician)

    return technician


@router.delete("/{technician_id}", response_model=Message)
async def delete_technician(
    technician_id: int,
    db: Annotated[AsyncSession, Depends(get_db)],
    current_user: Annotated[User, Depends(check_permission_simple("technicians:delete"))],
):
    """Delete a technician (soft delete)."""
    result = await db.execute(select(Technician).where(Technician.id == technician_id))
    technician = result.scalar_one_or_none()

    if not technician:
        raise HTTPException(status_code=404, detail="Technician not found")

    technician.is_active = False
    await db.commit()

    return Message(message="Technician deleted successfully")