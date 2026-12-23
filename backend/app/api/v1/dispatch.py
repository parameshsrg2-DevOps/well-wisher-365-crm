"""Dispatch API routes."""
from typing import Annotated, Optional
from datetime import datetime, date as date_type, date as datetime_date

from fastapi import APIRouter, Depends, HTTPException, status, Query
from fastapi.responses import JSONResponse
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, and_, func

from app.api.deps import get_db, get_current_active_user, check_permission_simple
from app.models.service import Service, ServiceStatus, Priority
from app.models.technician import Technician, TechnicianStatus
from app.models.customer import Customer
from app.schemas.dispatch import DispatchAssignment, DispatchSuggestion
from app.models.user import User

router = APIRouter()


@router.get("/suggestions", response_model=list[DispatchSuggestion])
async def get_dispatch_suggestions(
    db: Annotated[AsyncSession, Depends(get_db)],
    current_user: Annotated[User, Depends(check_permission_simple("dispatch:read"))],
    service_type: Optional[str] = Query(None, description="Service type filter"),
    priority: Optional[str] = Query(None, description="Priority filter"),
):
    """Get dispatch suggestions for pending services."""
    query = select(
        Technician.id.label("technician_id"),
        Technician.first_name.label("first_name"),
        Technician.last_name.label("last_name"),
        Technician.skills.label("skills"),
        Technician.is_available.label("is_available"),
        func.count(Service.id).label("assigned_count")
    ).join(
        Service, Service.assigned_to_id == Technician.id
    ).where(
        and_(
            Technician.status == TechnicianStatus.ACTIVE,
            Technician.is_available == True
        )
    )

    if service_type:
        query = query.where(Service.type == service_type)

    if priority:
        query = query.where(Service.priority == priority)

    query = query.group_by(
        Technician.id, Technician.first_name, Technician.last_name,
        Technician.skills, Technician.is_available
    ).order_by(
        Service.priority.desc(),
        func.count(Service.id)
    )

    result = await db.execute(query)

    suggestions = []
    for row in result.fetchall():
        skills_list = row.skills if row.skills else []
        suggestions.append(DispatchSuggestion(
            technician_id=row.technician_id,
            first_name=row.first_name,
            last_name=row.last_name,
            skills=skills_list,
            is_available=row.is_available,
            assigned_count=row.assigned_count
        ))

    return suggestions


@router.post("/assign", response_model=dict)
async def assign_service(
    assignment: DispatchAssignment,
    db: Annotated[AsyncSession, Depends(get_db)],
    current_user: Annotated[User, Depends(check_permission_simple("dispatch:write"))],
):
    """Assign a service to a technician(s)."""
    result = await db.execute(select(Service).where(Service.id == assignment.service_id))
    service = result.scalar_one_or_none()

    if not service:
        raise HTTPException(status_code=404, detail="Service not found")

    if service.status != ServiceStatus.SCHEDULED:
        raise HTTPException(
            status_code=400,
            detail=f"Cannot assign service with status: {service.status}"
        )

    # Verify technicians exist and are available
    for tech_id in assignment.technician_ids:
        result = await db.execute(
            select(Technician).where(
                and_(
                    Technician.id == tech_id,
                    Technician.status == TechnicianStatus.ACTIVE
                )
            )
        )
        tech = result.scalar_one_or_none()
        if not tech:
            raise HTTPException(status_code=404, detail=f"Technician {tech_id} not found or inactive")

    # Update service assignment
    service.assigned_to_id = assignment.technician_ids[0]
    service.status = ServiceStatus.IN_PROGRESS
    service.scheduled_at = assignment.start_time or datetime.utcnow()
    service.updated_by_id = current_user.id

    await db.commit()
    await db.refresh(service)

    return {
        "message": "Service assigned successfully",
        "service_id": service.id,
        "assigned_to_id": service.assigned_to_id
    }


@router.get("/schedule", response_model=dict)
async def get_daily_schedule(
    db: Annotated[AsyncSession, Depends(get_db)],
    current_user: Annotated[User, Depends(check_permission_simple("dispatch:read"))],
    date: Optional[str] = Query(None, description="Date (ISO format)"),
    technician_id: Optional[int] = Query(None, description="Filter by technician"),
):
    """Get daily schedule for technicians."""
    try:
        target_date = datetime.fromisoformat(date).date() if date else datetime.now().date()
    except ValueError:
        return JSONResponse(status_code=400, content={"error": "Invalid date format"})

    start_datetime = datetime.combine(target_date, datetime.min.time())
    end_datetime = datetime.combine(target_date, datetime.max.time())

    query = select(
        Technician.id.label("technician_id"),
        Technician.first_name,
        Technician.last_name,
        Service.id.label("service_id"),
        Service.title,
        Service.status,
        Service.scheduled_at,
        Service.due_date,
        Customer.company_name.label("customer"),
        Customer.first_name.label("customer_first_name"),
        Customer.last_name.label("customer_last_name")
    ).join(
        Service, Service.assigned_to_id == Technician.id
    ).join(
        Customer, Customer.id == Service.customer_id
    ).where(
        and_(
            func.date(Service.scheduled_at) == target_date,
            Service.is_active == True
        )
    )

    if technician_id:
        query = query.where(Technician.id == technician_id)

    query = query.order_by(Service.scheduled_at)

    result = await db.execute(query)

    schedule = {}
    for row in result.fetchall():
        tech_id = row.technician_id
        if tech_id not in schedule:
            schedule[tech_id] = {
                "technician_id": tech_id,
                "name": f"{row.first_name} {row.last_name}",
                "services": []
            }

        schedule[tech_id]["services"].append({
            "id": row.service_id,
            "title": row.title,
            "status": row.status,
            "scheduled_at": row.scheduled_at.isoformat() if row.scheduled_at else None,
            "due_date": row.due_date.isoformat() if row.due_date else None,
            "customer": row.customer or f"{row.customer_first_name} {row.customer_last_name}"
        })

    return {"date": str(target_date), "schedule": list(schedule.values())}