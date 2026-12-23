"""Quotes API routes."""
from typing import Annotated, Optional
from datetime import datetime, timedelta

from fastapi import APIRouter, Depends, HTTPException, status, Query
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, and_, or_, func

from app.api.deps import get_db, get_current_active_user, check_permission_simple
from app.models.invoice import Invoice, InvoiceStatus
from app.models.customer import Customer
from app.schemas.invoice import InvoiceCreate, InvoiceUpdate, InvoiceResponse
from app.schemas.common import Message, PaginatedResponse
from app.models.user import User

router = APIRouter()


@router.get("/", response_model=PaginatedResponse[InvoiceResponse])
async def list_quotes(
    db: Annotated[AsyncSession, Depends(get_db)],
    current_user: Annotated[User, Depends(check_permission_simple("quotes:read"))],
    search: Optional[str] = Query(None, description="Search term"),
    status: Optional[str] = Query(None, description="Filter by status"),
    customer_id: Optional[int] = Query(None, description="Filter by customer"),
    valid_before: Optional[str] = Query(None, description="Filter by validity date"),
    page: int = Query(1, ge=1, description="Page number"),
    page_size: int = Query(20, ge=1, le=100, description="Items per page"),
):
    """List quotes with filtering and pagination."""
    query = select(Invoice).join(Customer).where(Invoice.type == "quote")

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
    if valid_before:
        valid_date = datetime.fromisoformat(valid_before)
        query = query.where(Invoice.due_date <= valid_date)

    query = query.order_by(Invoice.issue_date.desc())

    count_query = select(func.count()).select_from(query.subquery())
    total = (await db.execute(count_query)).scalar()

    query = query.offset((page - 1) * page_size).limit(page_size)

    result = await db.execute(query)
    quotes = result.scalars().all()

    total_pages = (total + page_size - 1) // page_size if total > 0 else 0
    return PaginatedResponse(
        items=quotes,
        total=total,
        page=page,
        page_size=page_size,
        total_pages=total_pages,
    )


@router.get("/stats", response_model=dict)
async def get_quote_stats(
    db: Annotated[AsyncSession, Depends(get_db)],
    current_user: Annotated[User, Depends(check_permission_simple("quotes:read"))],
):
    """Get quote statistics."""
    total_result = await db.execute(
        select(func.count(Invoice.id)).where(Invoice.type == "quote")
    )
    total = total_result.scalar()

    status_counts = {}
    for status in ["draft", "sent", "accepted", "rejected", "expired"]:
        count_result = await db.execute(
            select(func.count(Invoice.id)).where(
                and_(Invoice.type == "quote", Invoice.status == status)
            )
        )
        status_counts[status] = count_result.scalar()

    pending_result = await db.execute(
        select(func.sum(Invoice.total_amount)).where(
            and_(
                Invoice.type == "quote",
                Invoice.status.in_(["draft", "sent"]),
                Invoice.due_date != None
            )
        )
    )
    pending_value = pending_result.scalar() or 0

    accepted_result = await db.execute(
        select(func.sum(Invoice.total_amount)).where(
            and_(Invoice.type == "quote", Invoice.status == "accepted")
        )
    )
    accepted_value = accepted_result.scalar() or 0

    return {
        "total_quotes": total,
        "pending_value": float(pending_value),
        "accepted_value": float(accepted_value),
        "status_breakdown": status_counts,
    }


@router.post("/", response_model=InvoiceResponse, status_code=status.HTTP_201_CREATED)
async def create_quote(
    quote_data: InvoiceCreate,
    db: Annotated[AsyncSession, Depends(get_db)],
    current_user: Annotated[User, Depends(check_permission_simple("quotes:write"))],
):
    """Create a new quote."""
    # Verify customer exists
    result = await db.execute(select(Customer).where(Customer.id == quote_data.customer_id))
    if not result.scalar_one_or_none():
        raise HTTPException(status_code=404, detail="Customer not found")

    # Set quote type
    quote_data.type = "quote"
    quote_data.prefix = quote_data.prefix or "QTE"

    # Generate quote number
    from app.api.v1.invoices import generate_invoice_number
    if not quote_data.number:
        quote_number = await generate_invoice_number(db, quote_data.prefix)
    else:
        quote_number = quote_data.number

    quote_dict = quote_data.model_dump(exclude_unset=True)
    quote_dict["number"] = quote_number
    quote_dict["created_by_id"] = current_user.id

    quote = Invoice(**quote_dict)
    db.add(quote)
    await db.commit()
    await db.refresh(quote)

    return quote


@router.get("/{quote_id}", response_model=InvoiceResponse)
async def get_quote(
    quote_id: int,
    db: Annotated[AsyncSession, Depends(get_db)],
    current_user: Annotated[User, Depends(check_permission_simple("quotes:read"))],
):
    """Get quote by ID."""
    result = await db.execute(
        select(Invoice).where(
            and_(Invoice.id == quote_id, Invoice.type == "quote")
        )
    )
    quote = result.scalar_one_or_none()

    if not quote:
        raise HTTPException(status_code=404, detail="Quote not found")

    return quote


@router.patch("/{quote_id}", response_model=InvoiceResponse)
async def update_quote(
    quote_id: int,
    quote_data: InvoiceUpdate,
    db: Annotated[AsyncSession, Depends(get_db)],
    current_user: Annotated[User, Depends(check_permission_simple("quotes:write"))],
):
    """Update a quote."""
    result = await db.execute(
        select(Invoice).where(
            and_(Invoice.id == quote_id, Invoice.type == "quote")
        )
    )
    quote = result.scalar_one_or_none()

    if not quote:
        raise HTTPException(status_code=404, detail="Quote not found")

    update_data = quote_data.model_dump(exclude_unset=True)
    for field, value in update_data.items():
        setattr(quote, field, value)

    quote.updated_by_id = current_user.id
    quote.was_updated = True
    await db.commit()
    await db.refresh(quote)

    return quote


@router.patch("/{quote_id}/status", response_model=InvoiceResponse)
async def update_quote_status(
    quote_id: int,
    status: str,
    db: Annotated[AsyncSession, Depends(get_db)],
    current_user: Annotated[User, Depends(check_permission_simple("quotes:write"))],
):
    """Update quote status."""
    result = await db.execute(
        select(Invoice).where(
            and_(Invoice.id == quote_id, Invoice.type == "quote")
        )
    )
    quote = result.scalar_one_or_none()

    if not quote:
        raise HTTPException(status_code=404, detail="Quote not found")

    valid_statuses = ["draft", "sent", "accepted", "rejected", "expired"]
    if status not in valid_statuses:
        raise HTTPException(status_code=400, detail=f"Invalid status. Must be one of: {valid_statuses}")

    quote.status = status
    quote.updated_by_id = current_user.id

    from datetime import datetime
    if status == "sent":
        quote.was_sent = datetime.utcnow()
    elif status == "accepted":
        # Could convert to invoice here
        pass

    await db.commit()
    await db.refresh(quote)

    return quote


@router.delete("/{quote_id}", response_model=Message)
async def delete_quote(
    quote_id: int,
    db: Annotated[AsyncSession, Depends(get_db)],
    current_user: Annotated[User, Depends(check_permission_simple("quotes:delete"))],
):
    """Delete a quote (soft delete)."""
    result = await db.execute(
        select(Invoice).where(
            and_(Invoice.id == quote_id, Invoice.type == "quote")
        )
    )
    quote = result.scalar_one_or_none()

    if not quote:
        raise HTTPException(status_code=404, detail="Quote not found")

    quote.is_active = False
    await db.commit()

    return Message(message="Quote deleted successfully")


@router.post("/{quote_id}/convert", response_model=InvoiceResponse)
async def convert_quote_to_invoice(
    quote_id: int,
    db: Annotated[AsyncSession, Depends(get_db)],
    current_user: Annotated[User, Depends(check_permission_simple("quotes:write"))],
):
    """Convert a quote to an invoice."""
    result = await db.execute(
        select(Invoice).where(
            and_(Invoice.id == quote_id, Invoice.type == "quote")
        )
    )
    quote = result.scalar_one_or_none()

    if not quote:
        raise HTTPException(status_code=404, detail="Quote not found")

    if quote.status != "accepted":
        raise HTTPException(status_code=400, detail="Only accepted quotes can be converted")

    # Create invoice from quote
    invoice_number = await generate_invoice_number(db, "INV")

    invoice = Invoice(
        number=invoice_number,
        prefix="INV",
        type="invoice",
        customer_id=quote.customer_id,
        service_id=quote.service_id,
        issue_date=datetime.utcnow(),
        due_date=quote.due_date,
        payment_terms=quote.payment_terms,
        items=quote.items,
        subtotal=quote.subtotal,
        tax_amount=quote.tax_amount,
        discount_amount=quote.discount_amount,
        total_amount=quote.total_amount,
        amount_paid=0.0,
        amount_due=quote.total_amount,
        tax_rate=quote.tax_rate,
        tax_type=quote.tax_type,
        tax_included=quote.tax_included,
        currency=quote.currency,
        exchange_rate=quote.exchange_rate,
        shipping_fee=quote.shipping_fee,
        other_charges=quote.other_charges,
        notes=quote.notes,
        terms_and_conditions=quote.terms_and_conditions,
        reference_number=quote.reference_number,
        po_number=quote.po_number,
        send_reminder=quote.send_reminder,
        reminder_days=quote.reminder_days,
        created_by_id=current_user.id,
    )

    db.add(invoice)
    await db.commit()
    await db.refresh(invoice)

    return invoice