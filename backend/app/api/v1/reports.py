"""Reports API routes."""
from typing import Annotated, Optional
from datetime import datetime, timedelta
import json

from fastapi import APIRouter, Depends, Query, Response
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, func, case
from fastapi.responses import JSONResponse

from app.api.deps import get_db, get_current_active_user, check_permission_simple
from app.models.invoice import Invoice, InvoiceStatus, Payment
from app.models.service import Service, ServiceStatus
from app.models.customer import Customer
from app.models.lead import Lead, LeadStatus
from app.models.user import User

router = APIRouter()


@router.get("/revenue")
async def revenue_report(
    db: Annotated[AsyncSession, Depends(get_db)],
    current_user: Annotated[User, Depends(check_permission_simple("reports:read"))],
    start_date: Optional[str] = Query(None, description="Start date (ISO format)"),
    end_date: Optional[str] = Query(None, description="End date (ISO format)"),
    group_by: str = Query("month", description="Group by: day, week, month, year"),
):
    """Generate revenue report."""
    try:
        start = datetime.fromisoformat(start_date) if start_date else datetime.now() - timedelta(days=365)
        end = datetime.fromisoformat(end_date) if end_date else datetime.now()
    except ValueError:
        return JSONResponse(
            status_code=400,
            content={"error": "Invalid date format. Use ISO format YYYY-MM-DD"}
        )

    # Get revenue data
    result = await db.execute(
        select(
            func.date_trunc(group_by, Invoice.issue_date).label("period"),
            func.sum(Invoice.total_amount).label("revenue"),
            func.sum(Invoice.tax_amount).label("tax"),
            func.count(Invoice.id).label("invoices")
        )
        .where(
            and_(
                Invoice.issue_date >= start,
                Invoice.issue_date <= end,
                Invoice.status.in_([InvoiceStatus.PAID, InvoiceStatus.PARTIALLY_PAID])
            )
        )
        .group_by(func.date_trunc(group_by, Invoice.issue_date))
        .order_by("period")
    )

    data = []
    for row in result.fetchall():
        data.append({
            "period": str(row.period),
            "revenue": float(row.revenue) if row.revenue else 0,
            "tax": float(row.tax) if row.tax else 0,
            "invoices": row.invoices
        })

    return {"start_date": start.isoformat(), "end_date": end.isoformat(), "group_by": group_by, "data": data}


@router.get("/customers")
async def customer_report(
    db: Annotated[AsyncSession, Depends(get_db)],
    current_user: Annotated[User, Depends(check_permission_simple("reports:read"))],
    start_date: Optional[str] = Query(None, description="Start date"),
    end_date: Optional[str] = Query(None, description="End date"),
):
    """Generate customer acquisition report."""
    try:
        start = datetime.fromisoformat(start_date) if start_date else datetime.now() - timedelta(days=365)
        end = datetime.fromisoformat(end_date) if end_date else datetime.now()
    except ValueError:
        return JSONResponse(
            status_code=400,
            content={"error": "Invalid date format"}
        )

    result = await db.execute(
        select(
            func.date_trunc("month", Customer.created_at).label("month"),
            func.count(Customer.id).label("new_customers"),
            func.sum(Customer.total_revenue).label("revenue")
        )
        .where(
            and_(
                Customer.created_at >= start,
                Customer.created_at <= end
            )
        )
        .group_by(func.date_trunc("month", Customer.created_at))
        .order_by("month")
    )

    data = []
    for row in result.fetchall():
        data.append({
            "month": str(row.month),
            "new_customers": row.new_customers,
            "revenue": float(row.revenue) if row.revenue else 0
        })

    return {"data": data}


@router.get("/services")
async def service_report(
    db: Annotated[AsyncSession, Depends(get_db)],
    current_user: Annotated[User, Depends(check_permission_simple("reports:read"))],
    status: Optional[str] = Query(None, description="Filter by service status"),
):
    """Generate service performance report."""
    result = await db.execute(
        select(
            Service.status,
            func.count(Service.id).label("count"),
            func.avg(Service.actual_amount).label("avg_amount")
        )
        .group_by(Service.status)
    )

    data = []
    for row in result.fetchall():
        data.append({
            "status": row.status,
            "count": row.count,
            "avg_amount": float(row.avg_amount) if row.avg_amount else 0
        })

    # Get technician performance
    tech_result = await db.execute(
        select(
            User.id.label("technician_id"),
            User.full_name.label("name"),
            func.count(Service.id).label("services_completed"),
            func.sum(Service.actual_amount).label("total_revenue")
        )
        .join(Service, Service.assigned_to_id == User.id)
        .where(Service.status == "completed")
        .group_by(User.id, User.full_name)
        .order_by(func.sum(Service.actual_amount).desc())
        .limit(10)
    )

    top_technicians = []
    for row in tech_result.fetchall():
        top_technicians.append({
            "technician_id": row.technician_id,
            "name": row.name,
            "services_completed": row.services_completed,
            "total_revenue": float(row.total_revenue) if row.total_revenue else 0
        })

    return {"services_by_status": data, "top_technicians": top_technicians}


@router.get("/leads")
async def lead_report(
    db: Annotated[AsyncSession, Depends(get_db)],
    current_user: Annotated[User, Depends(check_permission_simple("reports:read"))],
):
    """Generate lead conversion report."""
    result = await db.execute(
        select(
            Lead.status,
            func.count(Lead.id).label("count")
        )
        .group_by(Lead.status)
    )

    status_counts = {}
    for row in result.fetchall():
        status_counts[row.status] = row.count

    total_leads = sum(status_counts.values())

    # Conversion metrics
    qualified = status_counts.get("qualified", 0)
    converted = status_counts.get("converted", 0)
    conversion_rate = (converted / total_leads * 100) if total_leads > 0 else 0

    return {
        "total_leads": total_leads,
        "status_distribution": status_counts,
        "conversion_rate": round(conversion_rate, 2),
        "qualified_leads": qualified,
        "converted_leads": converted
    }


@router.get("/financial-summary")
async def financial_summary(
    db: Annotated[AsyncSession, Depends(get_db)],
    current_user: Annotated[User, Depends(check_permission_simple("reports:read"))],
    start_date: Optional[str] = Query(None),
    end_date: Optional[str] = Query(None),
):
    """Generate financial summary."""
    try:
        start = datetime.fromisoformat(start_date) if start_date else datetime.now() - timedelta(days=30)
        end = datetime.fromisoformat(end_date) if end_date else datetime.now()
    except ValueError:
        return JSONResponse(status_code=400, content={"error": "Invalid date format"})

    # Revenue
    revenue_result = await db.execute(
        select(func.sum(Invoice.total_amount))
        .where(
            and_(
                Invoice.issue_date >= start,
                Invoice.issue_date <= end,
                Invoice.status.in_([InvoiceStatus.PAID, InvoiceStatus.PARTIALLY_PAID])
            )
        )
    )
    total_revenue = revenue_result.scalar() or 0

    # Payments
    payments_result = await db.execute(
        select(func.sum(Payment.amount))
        .join(Invoice)
        .where(
            and_(
                Invoice.issue_date >= start,
                Invoice.issue_date <= end
            )
        )
    )
    total_payments = payments_result.scalar() or 0

    # Outstanding
    outstanding_result = await db.execute(
        select(func.sum(Invoice.amount_due))
        .where(
            and_(
                Invoice.issue_date >= start,
                Invoice.issue_date <= end,
                Invoice.status.in_([InvoiceStatus.DENT, InvoiceStatus.OVERDUE])
            )
        )
    )
    outstanding = outstanding_result.scalar() or 0

    # Services revenue
    services_result = await db.execute(
        select(func.sum(Service.actual_amount))
        .where(
            and_(
                Service.scheduled_at >= start,
                Service.scheduled_at <= end,
                Service.status == ServiceStatus.COMPLETED
            )
        )
    )
    services_revenue = services_result.scalar() or 0

    return {
        "period": {"start": start.isoformat(), "end": end.isoformat()},
        "revenue": {
            "total": float(total_revenue),
            "from_invoices": float(total_revenue),
            "from_services": float(services_revenue)
        },
        "payments": float(total_payments),
        "outstanding": float(outstanding or 0),
        "net_income": float(total_revenue + services_revenue - (outstanding or 0))
    }