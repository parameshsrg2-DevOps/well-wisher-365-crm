"""Customers API routes."""
from typing import Annotated, Optional

from fastapi import APIRouter, Depends, HTTPException, status, Query
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, and_, or_, func

from app.api.deps import get_db, get_current_active_user, check_permission_simple
from app.models.customer import Customer
from app.models.user import User
from app.schemas.customer import CustomerCreate, CustomerUpdate, CustomerResponse
from app.schemas.common import Message, PaginationParams, PaginatedResponse

router = APIRouter()


@router.get("/", response_model=PaginatedResponse[CustomerResponse])
async def list_customers(
    db: Annotated[AsyncSession, Depends(get_db)],
    current_user: Annotated[User, Depends(check_permission_simple("customers:read"))],
    search: Optional[str] = Query(None, description="Search term"),
    status: Optional[str] = Query(None, description="Filter by status"),
    assigned_to: Optional[int] = Query(None, description="Filter by assigned user"),
    is_active: Optional[bool] = Query(None, description="Filter by active status"),
    page: int = Query(1, ge=1, description="Page number"),
    page_size: int = Query(20, ge=1, le=100, description="Items per page"),
):
    """List customers with filtering and pagination."""
    query = select(Customer)

    if search:
        search_term = f"%{search}%"
        query = query.where(
            or_(
                Customer.first_name.ilike(search_term),
                Customer.last_name.ilike(search_term),
                Customer.email.ilike(search_term),
                Customer.company_name.ilike(search_term),
            )
        )

    if status:
        query = query.where(Customer.status == status)

    if assigned_to:
        query = query.where(Customer.assigned_to_id == assigned_to)

    if is_active is not None:
        query = query.where(Customer.is_active == is_active)

    query = query.order_by(Customer.created_at.desc())

    count_query = select(func.count()).select_from(query.subquery())
    total = (await db.execute(count_query)).scalar()

    query = query.offset((page - 1) * page_size).limit(page_size)

    result = await db.execute(query)
    customers = result.scalars().all()

    total_pages = (total + page_size - 1) // page_size if total > 0 else 0
    return PaginatedResponse(
        items=customers,
        total=total,
        page=page,
        page_size=page_size,
        total_pages=total_pages,
    )


@router.get("/stats", response_model=dict)
async def get_customer_stats(
    db: Annotated[AsyncSession, Depends(get_db)],
    current_user: Annotated[User, Depends(check_permission_simple("customers:read"))],
):
    """Get customer statistics."""
    total_result = await db.execute(select(func.count(Customer.id)))
    total = total_result.scalar()

    active_result = await db.execute(
        select(func.count(Customer.id)).where(Customer.status == "active")
    )
    active_count = active_result.scalar()

    total_revenue_result = await db.execute(select(func.sum(Customer.total_revenue)))
    total_revenue = total_revenue_result.scalar() or 0

    return {
        "total_customers": total,
        "active_customers": active_count,
        "total_revenue": float(total_revenue),
    }


@router.post("/", response_model=CustomerResponse, status_code=status.HTTP_201_CREATED)
async def create_customer(
    customer_data: CustomerCreate,
    db: Annotated[AsyncSession, Depends(get_db)],
    current_user: Annotated[User, Depends(check_permission_simple("customers:write"))],
):
    """Create a new customer."""
    if customer_data.email:
        result = await db.execute(select(Customer).where(Customer.email == customer_data.email))
        if result.scalar_one_or_none():
            raise HTTPException(status_code=400, detail="Customer with this email already exists")

    customer = Customer(**customer_data.model_dump(exclude_unset=True))
    customer.created_by_id = current_user.id

    db.add(customer)
    await db.commit()
    await db.refresh(customer)

    return customer


@router.get("/{customer_id}", response_model=CustomerResponse)
async def get_customer(
    customer_id: int,
    db: Annotated[AsyncSession, Depends(get_db)],
    current_user: Annotated[User, Depends(check_permission_simple("customers:read"))],
):
    """Get customer by ID."""
    result = await db.execute(select(Customer).where(Customer.id == customer_id))
    customer = result.scalar_one_or_none()

    if not customer:
        raise HTTPException(status_code=404, detail="Customer not found")

    return customer


@router.patch("/{customer_id}", response_model=CustomerResponse)
async def update_customer(
    customer_id: int,
    customer_data: CustomerUpdate,
    db: Annotated[AsyncSession, Depends(get_db)],
    current_user: Annotated[User, Depends(check_permission_simple("customers:write"))],
):
    """Update a customer."""
    result = await db.execute(select(Customer).where(Customer.id == customer_id))
    customer = result.scalar_one_or_none()

    if not customer:
        raise HTTPException(status_code=404, detail="Customer not found")

    update_data = customer_data.model_dump(exclude_unset=True)
    for field, value in update_data.items():
        setattr(customer, field, value)

    customer.updated_by_id = current_user.id
    await db.commit()
    await db.refresh(customer)

    return customer


@router.delete("/{customer_id}", response_model=Message)
async def delete_customer(
    customer_id: int,
    db: Annotated[AsyncSession, Depends(get_db)],
    current_user: Annotated[User, Depends(check_permission_simple("customers:delete"))],
):
    """Delete a customer (soft delete)."""
    result = await db.execute(select(Customer).where(Customer.id == customer_id))
    customer = result.scalar_one_or_none()

    if not customer:
        raise HTTPException(status_code=404, detail="Customer not found")

    customer.is_active = False
    await db.commit()

    return Message(message="Customer deleted successfully")