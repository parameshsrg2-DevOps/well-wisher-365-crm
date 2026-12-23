"""API dependencies."""
from datetime import datetime, timedelta, timezone
from typing import Optional, Annotated

from fastapi import Depends, HTTPException, status, Query
from fastapi.security import OAuth2PasswordBearer, OAuth2PasswordRequestForm
from jose import JWTError, jwt
from pydantic import ValidationError
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, and_, or_, func

from app.config import get_settings
from app.database import AsyncSessionLocal
from app.models.user import User, UserRole, UserStatus
from app.schemas.auth import TokenPayload, UserResponse
from app.schemas.lead import LeadFilters, LeadSorting
from app.schemas.common import PaginationParams, FilterParams

settings = get_settings()

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/api/v1/auth/login")


async def get_db() -> AsyncSession:
    """Get database session."""
    async with AsyncSessionLocal() as session:
        yield session


async def get_current_user(
    token: Annotated[str, Depends(oauth2_scheme)],
    db: Annotated[AsyncSession, Depends(get_db)]
) -> User:
    """Get current authenticated user."""
    credentials_exception = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Could not validate credentials",
        headers={"WWW-Authenticate": "Bearer"},
    )

    try:
        payload = jwt.decode(
            token,
            settings.SECRET_KEY,
            algorithms=[settings.ALGORITHM],
        )

        user_id: str = payload.get("sub")
        if user_id is None:
            raise credentials_exception

        token_type: str = payload.get("type")
        if token_type != "access":
            raise credentials_exception

    except JWTError:
        raise credentials_exception

    user_result = await db.execute(select(User).where(User.id == int(user_id)))
    user = user_result.scalar_one_or_none()

    if user is None:
        raise credentials_exception

    if not user.is_active:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Inactive user account",
        )

    return user


async def get_current_active_user(
    current_user: Annotated[User, Depends(get_current_user)]
) -> User:
    """Get current active user."""
    return current_user


async def get_current_superuser(
    current_user: Annotated[User, Depends(get_current_user)]
) -> User:
    """Get current superuser."""
    if not current_user.is_superuser:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Not enough permissions for superuser access",
        )
    return current_user


def check_role(required_roles: list[UserRole]):
    """Dependency decorator to check user role."""
    def role_checker(
        current_user: Annotated[User, Depends(get_current_user)]
    ) -> User:
        if current_user.role not in required_roles and not current_user.is_superuser:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="Insufficient permissions",
            )
        return current_user
    return role_checker


def check_permission(permission: str):
    """Dependency decorator to check specific permission."""
    def permission_checker(
        current_user: Annotated[User, Depends(get_current_user)]
    ) -> User:
        if current_user.is_superuser:
            return current_user

        # Get user permissions from role
        user_permissions = get_user_permissions(current_user.role)

        if permission not in user_permissions:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail=f"Missing permission: {permission}",
            )
        return current_user
    return permission_checker


def get_user_permissions(role: UserRole) -> list[str]:
    """Get permissions for a user role."""
    permission_map = {
        UserRole.ADMIN: ["*"],
        UserRole.MANAGER: ["users:read", "users:write", "leads:*", "customers:*", "services:*", "technicians:*", "invoices:*", "inventory:*", "reports:*"],
        UserRole.TECHNICIAN: ["leads:read", "customers:read", "services:read", "services:write", "my_services:*", "my_technician:*"],
        UserRole.CUSTOMER_SERVICE: ["users:read", "customers:*", "leads:*", "services:*", "quotes:*"],
        UserRole.ACCOUNTANT: ["customers:read", "invoices:*", "payments:*", "reports:*"],
        UserRole.DELIVERER: ["services:read", "my_services:*", "inventory:*", "customers:read"],
        UserRole.VIEWER: ["leads:read", "customers:read", "services:read", "quotes:read", "invoices:read"],
    }
    return permission_map.get(role, [])


def check_permission_simple(required_permission: str):
    """Check if user has required permission."""
    def checker(
        current_user: Annotated[User, Depends(get_current_user)]
    ) -> bool:
        if current_user.is_superuser:
            return True

        user_permissions = get_user_permissions(current_user.role)

        # Check wildcard permissions
        if "*" in user_permissions:
            return True

        # Check specific permission
        if required_permission in user_permissions:
            return True

        # Check wildcard permissions like "leads:*"
        for perm in user_permissions:
            if perm.endswith("*"):
                prefix = perm[:-1]
                if required_permission.startswith(prefix):
                    return True

        return False
    return checker


# Pagination and filtering parameters
async def get_pagination_params(
    page: int = Query(default=1, ge=1),
    page_size: int = Query(default=20, ge=1, le=100),
) -> PaginationParams:
    """Get pagination parameters."""
    return PaginationParams(page=page, page_size=page_size)


async def get_lead_filters(
    search: Optional[str] = Query(
        default=None,
        description="Search term for name, email, company"
    ),
    status: Optional[str] = Query(default=None, description="Filter by lead status"),
    source: Optional[str] = Query(default=None, description="Filter by lead source"),
    priority: Optional[str] = Query(default=None, description="Filter by priority"),
    assigned_to: Optional[int] = Query(default=None, description="Filter by assigned user"),
    is_active: Optional[bool] = Query(default=None, description="Filter by active status"),
) -> Optional[LeadFilters]:
    """Get lead filter parameters."""
    from app.models.lead import LeadStatus, LeadSource, LeadPriority

    filters = LeadFilters(
        search=search,
        is_active=is_active,
    )

    if status:
        try:
            filters.status = LeadStatus(status)
        except ValueError:
            pass

    if source:
        try:
            filters.source = LeadSource(source)
        except ValueError:
            pass

    if priority:
        try:
            filters.priority = LeadPriority(priority)
        except ValueError:
            pass

    if assigned_to:
        filters.assigned_to = assigned_to

    return filters if any([filters.search, filters.status, filters.source,
                           filters.priority, filters.assigned_to, filters.is_active is not None]) else None


async def get_lead_sorting(
    sort_by: Optional[str] = Query(default="created_at", description="Sort by field"),
    sort_order: str = Query(default="desc", description="Sort order: asc or desc"),
) -> LeadSorting:
    """Get lead sorting parameters."""
    return LeadSorting(sort_by=sort_by, sort_order=sort_order)


def get_timezone_aware_datetime() -> datetime:
    """Get current timezone-aware datetime."""
    return datetime.now(timezone.utc)