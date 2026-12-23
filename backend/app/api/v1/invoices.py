"""Invoices API routes."""
from datetime import datetime
from typing import Annotated, Optional

from fastapi import APIRouter, Depends, HTTPException, status, Query
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, and_, or_, func

from app.api.deps import get_db, get_current_active_user, check_permission_simple
from app.models.invoice import Invoice, InvoiceStatus, InvoiceItem, Payment
from app.models.customer import Customer
from app.models.user import User
from app.schemas.invoice import (
    InvoiceCreate, InvoiceUpdate, InvoiceResponse, PaymentCreate, PaymentResponse
)
from app.schemas.common import Message, PaginatedResponse

router = APIRouter()


async def generate_invoice_number(db: AsyncSession, prefix: str) -> str:
    """Generate a unique invoice number."""
    from datetime import datetime as dt
    timestamp = dt.now().strftime("%Y%m%d%H%M%S")
    base_number = f"{prefix}-{timestamp}"

    result = await db.execute(
        select(Invoice.id).where(Invoice.number.startswith(base_number)).order_by(Invoice.id.desc())
    )
    existing = result.scalar_one_or_none()

    if existing:
        return f"{base_number}-{existing + 1}"
    return base_number


@router.get("/", response_model=PaginatedResponse[InvoiceResponse])
async def list_invoices(
    db: Annotated[AsyncSession, Depends(get_db)],
    current_user: Annotated[User, Depends(check_permission_simple("invoices:read"))],
    search: Optional[str] = Query(None, description="Search term"),
    status: Optional[str] = Query(None, description="Filter by status"),
    customer_id: Optional[int] = Query(None, description="Filter by customer"),
    due_before: Optional[str] = Query(None, description="Filter by due date before (ISO format)"),
    overdue_only: bool = Query(False, description="Show only overdue invoices"),
    page: int = Query(1, ge=1, description="Page number"),
    page_size: int = Query(20, ge=1, le=100, description="Items per page"),
):
    """List invoices with filtering and pagination."""
    query = select(Invoice).join(Customer)

    if search:
        search_term = f"%{search}%"
        query = query.where(
            or_(
                Invoice.number.ilike(search_term),
                Customer.company_name.ilike(search_term),
                Customer.first_name.ilike(search_term),
                Customer.last_name.ilike(search_term),
            )
        )

    if status:
        query = query.where(Invoice.status == status)
    if customer_id:
        query = query.where(Invoice.customer_id == customer_id)
    if overdue_only:
        from datetime import datetime
        query = query.where(
            and_(
                Invoice.status == InvoiceStatus.OVERDUE,
                Invoice.due_date != None
            )
        )

    query = query.order_by(Invoice.issue_date.desc())

    count_query = select(func.count()).select_from(query.subquery())
    total = (await db.execute(count_query)).scalar()

    query = query.offset((page - 1) * page_size).limit(page_size)

    result = await db.execute(query)
    invoices = result.scalars().all()

    total_pages = (total + page_size - 1) // page_size if total > 0 else 0
    return PaginatedResponse(
        items=invoices,
        total=total,
        page=page,
        page_size=page_size,
        total_pages=total_pages,
    )


@router.get("/stats", response_model=dict)
async def get_invoice_stats(
    db: Annotated[AsyncSession, Depends(get_db)],
    current_user: Annotated[User, Depends(check_permission_simple("invoices:read"))],
):
    """Get invoice statistics."""
    total_result = await db.execute(select(func.count(Invoice.id)))
    total = total_result.scalar()

    status_counts = {}
    for status in InvoiceStatus:
        count_result = await db.execute(
            select(func.count(Invoice.id)).where(Invoice.status == status.value)
        )
        status_counts[status.value] = count_result.scalar()

    total_revenue_result = await db.execute(select(func.sum(Invoice.total_amount)))
    total_revenue = total_revenue_result.scalar() or 0

    amount_paid_result = await db.execute(select(func.sum(Invoice.amount_paid)))
    amount_paid = amount_paid_result.scalar() or 0

    amount_due_result = await db.execute(select(func.sum(Invoice.amount_due)))
    amount_due = amount_due_result.scalar() or 0

    overdue_result = await db.execute(
        select(func.count(Invoice.id)).where(Invoice.status == InvoiceStatus.OVERDUE)
    )
    overdue_count = overdue_result.scalar()

    return {
        "total_invoices": total,
        "total_revenue": float(total_revenue),
        "amount_paid": float(amount_paid),
        "amount_due": float(amount_due),
        "status_breakdown": status_counts,
        "overdue_count": overdue_count,
    }


@router.post("/", response_model=InvoiceResponse, status_code=status.HTTP_201_CREATED)
async def create_invoice(
    invoice_data: InvoiceCreate,
    db: Annotated[AsyncSession, Depends(get_db)],
    current_user: Annotated[User, Depends(check_permission_simple("invoices:write"))],
):
    """Create a new invoice."""
    # Verify customer exists
    result = await db.execute(select(Customer).where(Customer.id == invoice_data.customer_id))
    if not result.scalar_one_or_none():
        raise HTTPException(status_code=404, detail="Customer not found")

    # Verify service exists if provided
    if invoice_data.service_id:
        from app.models.service import Service
        result = await db.execute(select(Service).where(Service.id == invoice_data.service_id))
        if not result.scalar_one_or_none():
            raise HTTPException(status_code=404, detail="Service not found")

    # Generate invoice number if not provided
    if not invoice_data.number:
        invoice_number = await generate_invoice_number(db, invoice_data.prefix)
    else:
        invoice_number = invoice_data.number

    # Create invoice
    invoice_dict = invoice_data.model_dump(exclude_unset=True)
    invoice_dict["number"] = invoice_number
    invoice_dict["created_by_id"] = current_user.id

    invoice = Invoice(**invoice_dict)
    db.add(invoice)
    await db.commit()
    await db.refresh(invoice)

    return invoice


@router.get("/{invoice_id}", response_model=InvoiceResponse)
async def get_invoice(
    invoice_id: int,
    db: Annotated[AsyncSession, Depends(get_db)],
    current_user: Annotated[User, Depends(check_permission_simple("invoices:read"))],
):
    """Get invoice by ID."""
    result = await db.execute(select(Invoice).where(Invoice.id == invoice_id))
    invoice = result.scalar_one_or_none()

    if not invoice:
        raise HTTPException(status_code=404, detail="Invoice not found")

    return invoice


@router.patch("/{invoice_id}", response_model=InvoiceResponse)
async def update_invoice(
    invoice_id: int,
    invoice_data: InvoiceUpdate,
    db: Annotated[AsyncSession, Depends(get_db)],
    current_user: Annotated[User, Depends(check_permission_simple("invoices:write"))],
):
    """Update an invoice."""
    result = await db.execute(select(Invoice).where(Invoice.id == invoice_id))
    invoice = result.scalar_one_or_none()

    if not invoice:
        raise HTTPException(status_code=404, detail="Invoice not found")

    update_data = invoice_data.model_dump(exclude_unset=True)
    for field, value in update_data.items():
        setattr(invoice, field, value)

    invoice.updated_by_id = current_user.id
    invoice.was_updated = True
    await db.commit()
    await db.refresh(invoice)

    return invoice


@router.patch("/{invoice_id}/status", response_model=InvoiceResponse)
async def update_invoice_status(
    db: Annotated[AsyncSession, Depends(get_db)],
    current_user: Annotated[User, Depends(check_permission_simple("invoices:write"))],
    invoice_id: int,
    status: str = Query(..., description="New status"),
):
    """Update invoice status."""
    result = await db.execute(select(Invoice).where(Invoice.id == invoice_id))
    invoice = result.scalar_one_or_none()

    if not invoice:
        raise HTTPException(status_code=404, detail="Invoice not found")

    valid_statuses = [s.value for s in InvoiceStatus]
    if status not in valid_statuses:
        raise HTTPException(status_code=400, detail=f"Invalid status. Must be one of: {valid_statuses}")

    invoice.status = status
    invoice.updated_by_id = current_user.id
    invoice.was_updated = True
    if status == InvoiceStatus.PAID.value:
        invoice.paid_at = datetime.utcnow()
    elif status == InvoiceStatus.SENT.value:
        invoice.was_sent = datetime.utcnow()

    await db.commit()
    await db.refresh(invoice)

    return invoice


@router.delete("/{invoice_id}", response_model=Message)
async def delete_invoice(
    invoice_id: int,
    db: Annotated[AsyncSession, Depends(get_db)],
    current_user: Annotated[User, Depends(check_permission_simple("invoices:delete"))],
):
    """Delete an invoice (soft delete)."""
    result = await db.execute(select(Invoice).where(Invoice.id == invoice_id))
    invoice = result.scalar_one_or_none()

    if not invoice:
        raise HTTPException(status_code=404, detail="Invoice not found")

    invoice.is_active = False
    await db.commit()

    return Message(message="Invoice deleted successfully")


@router.post("/{invoice_id}/payments", response_model=PaymentResponse)
async def record_payment(
    invoice_id: int,
    payment_data: PaymentCreate,
    db: Annotated[AsyncSession, Depends(get_db)],
    current_user: Annotated[User, Depends(check_permission_simple("invoices:write"))],
):
    """Record a payment for an invoice."""
    result = await db.execute(select(Invoice).where(Invoice.id == invoice_id))
    invoice = result.scalar_one_or_none()

    if not invoice:
        raise HTTPException(status_code=404, detail="Invoice not found")

    if invoice.status == "paid" and invoice.amount_paid + payment_data.amount > invoice.total_amount:
        raise HTTPException(
            status_code=400,
            detail="Payment amount exceeds remaining balance"
        )

    payment = Payment(
        **payment_data.model_dump(exclude_unset=True),
        received_at=datetime.utcnow()
    )

    db.add(payment)
    await db.commit()
    await db.refresh(payment)

    # Update invoice status if fully paid
    invoice.amount_paid = (invoice.amount_paid or 0) + payment_data.amount
    invoice.amount_due = invoice.total_amount - invoice.amount_paid

    if invoice.amount_due <= 0:
        invoice.status = InvoiceStatus.PAID
        invoice.paid_at = datetime.utcnow()
    elif invoice.amount_due < invoice.total_amount:
        invoice.status = InvoiceStatus.PARTIALLY_PAID

    await db.commit()

    return payment