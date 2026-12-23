"""Authentication service."""
import secrets
import string
from datetime import datetime, timedelta, timezone

from fastapi import Depends, HTTPException, status
from fastapi.security import OAuth2PasswordRequestForm
from jose import JWTError, jwt
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select

from app.config import get_settings
from app.database import AsyncSessionLocal
from app.models.user import User, UserRole, UserStatus
from app.schemas.auth import Token, TokenPayload, LoginRequest, PasswordChange, PasswordResetRequest, PasswordResetConfirm, EmailVerificationRequest, TwoFactorVerify, TwoFactorSetupResponse, RefreshTokenRequest
from app.schemas.common import Message


settings = get_settings()


async def get_db() -> AsyncSession:
    """Get database session."""
    async with AsyncSessionLocal() as session:
        yield session


async def authenticate_user(email: str, password: str, db: AsyncSession) -> Optional[User]:
    """Authenticate user by email and password."""
    result = await db.execute(select(User).where(User.email == email))
    user = result.scalar_one_or_none()

    if not user or not user.is_active:
        return None

    # Check password
    if not user.check_password(password):
        return None

    return user


async def create_access_token(user: User, expires_minutes: Optional[int] = None) -> str:
    """Create JWT access token."""
    if expires_minutes is None:
        expires_minutes = settings.ACCESS_TOKEN_EXPIRE_MINUTES

    expires_at = datetime.now(timezone.utc) + timedelta(minutes=expires_minutes)

    # Get user's permissions based on role
    permissions = get_user_permissions(user.role)

    to_encode = {
        "sub": str(user.id),
        "email": user.email,
        "username": user.username,
        "role": user.role.value,
        "permissions": permissions,
        "type": "access",
        "exp": int(expires_at.timestamp()),
        "iat": int(datetime.now(timezone.utc).timestamp()),
    }

    encoded_jwt = jwt.encode(
        to_encode,
        settings.SECRET_KEY,
        algorithm=settings.ALGORITHM,
    )

    return encoded_jwt


async def create_refresh_token(user: User) -> str:
    """Create JWT refresh token."""
    expires_at = datetime.now(timezone.utc) + timedelta(minutes=settings.REFRESH_TOKEN_EXPIRE_MINUTES)

    to_encode = {
        "sub": str(user.id),
        "email": user.email,
        "username": user.username,
        "role": user.role.value,
        "type": "refresh",
        "exp": int(expires_at.timestamp()),
        "iat": int(datetime.now(timezone.utc).timestamp()),
    }

    encoded_jwt = jwt.encode(
        to_encode,
        settings.SECRET_KEY,
        algorithm=settings.ALGORITHM,
    )

    return encoded_jwt


def get_user_permissions(role: UserRole) -> List[str]:
    """Get permissions for a user role."""
    permission_map = {
        UserRole.ADMIN: [
            "users:read", "users:write", "users:delete",
            "leads:read", "leads:write", "leads:delete",
            "customers:read", "customers:write", "customers:delete",
            "services:read", "services:write", "services:delete",
            "technicians:read", "technicians:write",
            "invoices:read", "invoices:write", "invoices:delete",
            "inventory:read", "inventory:write",
            "reports:read",
            "settings:read", "settings:write",
            "config:read", "config:write",
        ],
        UserRole.MANAGER: [
            "users:read", "users:write",
            "leads:read", "leads:write",
            "customers:read", "customers:write",
            "services:read", "services:write",
            "technicians:read", "technicians:write",
            "invoices:read", "invoices:write",
            "inventory:read", "inventory:write",
            "reports:read",
            "reports:write",
            "reports:export",
            "settings:read", "settings:write",
        ],
        UserRole.TECHNICIAN: [
            "leads:read",
            "customers:read",
            "services:read",
            "my_services:read",
            "my_services:write",
            "invoices:read",
            "my_invoices:read",
            "inventory:read",
            "reports:read",
            "my_profile:read",
        ],
        UserRole.CUSTOMER_SERVICE: [
            "users:read",
            "customers:read", "customers:write",
            "leads:read", "leads:write",
            "services:read", "services:write",
            "invoices:read", "invoices:write",
            "inventory:read",
            "reports:read",
            "quotes:read", "quotes:write",
            "my_profile:read",
        ],
        UserRole.ACCOUNTANT: [
            "invoices:read", "invoices:write",
            "customers:read",
            "reports:read", "reports:export",
            "payments:read",
            "my_profile:read",
        ],
        UserRole.DELIVERER: [
            "services:read",
            "my_services:read",
            "invoices:read",
            "inventory:read",
            "my_profile:read",
        ],
        UserRole.VIEWER: [
            "leads:read",
            "customers:read",
            "services:read",
            "my_services:read",
            "invoices:read",
            "quotes:read",
            "reports:read",
            "my_profile:read",
        ],
    }

    return permission_map.get(role, [])


async def verify_token(token: str, db: AsyncSession) -> Optional[TokenPayload]:
    """Verify JWT token and return payload."""
    try:
        payload = jwt.decode(
            token,
            settings.SECRET_KEY,
            algorithms=[settings.ALGORITHM],
        )

        user_id: str = payload.get("sub")
        if user_id is None:
            return None

        # Check token type
        token_type: str = payload.get("type")
        if token_type != "access":
            return None

        # Get user from DB
        result = await db.execute(select(User).where(User.id == int(user_id)))
        user = result.scalar_one_or_none()

        if user is None or not user.is_active:
            return None

        return TokenPayload(
            sub=str(user.id),
            email=user.email,
            username=user.username,
            role=UserRole(payload.get("role", "viewer")),
            permissions=payload.get("permissions", []),
            exp=payload.get("exp"),
            iat=payload.get("iat"),
            type=payload.get("type"),
        )

    except JWTError:
        return None


async def get_current_user(
    token: str = ...,
    db: AsyncSession = ...,
) -> User:
    """Get current authenticated user."""
    payload = await verify_token(token, db)
    if payload is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid authentication credentials",
            headers={"WWW-Authenticate": "Bearer"},
        )

    user = await get_user_by_id(payload.sub, db)
    if user is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="User not found",
        )

    if not user.is_active:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="User account is disabled",
        )

    return user


async def get_user_by_id(user_id: str, db: AsyncSession) -> Optional[User]:
    """Get user by ID."""
    result = await db.execute(select(User).where(User.id == int(user_id)))
    return result.scalar_one_or_none()


async def get_current_active_superuser(
    current_user: User = ...,
) -> User:
    """Get current active superuser."""
    if not current_user.is_superuser:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Not enough permissions",
        )
    return current_user


async def check_permission(
    permission: str,
    current_user: User = ...,
) -> bool:
    """Check if user has required permission."""
    if current_user.is_superuser:
        return True

    user_permissions = current_user.role_permissions if hasattr(current_user, 'role_permissions') else get_user_permissions(current_user.role)

    if permission in user_permissions:
        return True

    return False


async def hash_password(password: str) -> str:
    """Hash password using passlib."""
    from passlib.context import CryptContext

    pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")
    return pwd_context.hash(password)


async def verify_password(plain_password: str, hashed_password: str) -> bool:
    """Verify password against hash."""
    from passlib.context import CryptContext

    pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")
    return pwd_context.verify(plain_password, hashed_password)


async def send_email_verification(user: User, db: AsyncSession) -> Message:
    """Send email verification email."""
    # Generate verification token
    import secrets
    token = secrets.token_urlsafe(32)

    user.verification_token = token
    user.email_verified_at = None  # Reset
    await db.commit()

    # TODO: Send actual email
    # For now, return message
    return Message(
        message="Email verification token generated",
        detail=f"Token: {token}"
    )


async def send_password_reset_email(user: User, db: AsyncSession) -> Message:
    """Send password reset email."""
    import secrets
    token = secrets.token_urlsafe(32)

    user.reset_password_token = token
    user.reset_password_expiry = datetime.now(timezone.utc) + timedelta(hours=2)
    await db.commit()

    # TODO: Send actual email
    return Message(
        message="Password reset email sent",
        detail="Check your email for password reset instructions"
    )


async def confirm_password_reset(token: str, new_password: str, db: AsyncSession) -> Message:
    """Confirm password reset with token."""
    result = await db.execute(select(User).where(User.reset_password_token == token))
    user = result.scalar_one_or_none()

    if not user or user.reset_password_expiry < datetime.now(timezone.utc):
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Invalid or expired reset token",
        )

    # Hash and update password
    user.password_hash = await hash_password(new_password)
    user.reset_password_token = None
    user.reset_password_expiry = None
    await db.commit()

    return Message(
        message="Password reset successfully",
        detail="Your password has been updated"
    )