"""Authentication routes."""
from datetime import datetime, timedelta, timezone
from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException, status, Body
from fastapi.security import OAuth2PasswordRequestForm
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, and_

from app.config import get_settings
from app.database import AsyncSessionLocal
from app.api.deps import get_db, get_current_user, get_current_active_user
from app.models.user import User, UserRole, UserStatus
from app.schemas.auth import (
    Token, TokenPayload, LoginRequest, PasswordChange,
    PasswordResetRequest, PasswordResetConfirm, UserCreate, UserResponse
)
from app.schemas.common import Message
from app.services.auth_service import (
    verify_password, hash_password, create_access_token,
    create_refresh_token, get_user_permissions
)

settings = get_settings()

router = APIRouter()


@router.post("/login", response_model=Token)
async def login(
    form_data: Annotated[OAuth2PasswordRequestForm, Depends()],
    db: Annotated[AsyncSession, Depends(get_db)]
):
    """Login endpoint."""
    user = await db.execute(
        select(User).where(
            and_(User.email == form_data.username, User.is_active == True)
        )
    )
    user = user.scalar_one_or_none()

    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect email or password",
            headers={"WWW-Authenticate": "Bearer"},
        )

    if not await verify_password(form_data.password, user.password_hash):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect email or password",
            headers={"WWW-Authenticate": "Bearer"},
        )

    # Update last login
    user.last_login_at = datetime.now(timezone.utc)
    await db.commit()

    access_token = await create_access_token(user)
    refresh_token = await create_refresh_token(user)

    return {
        "access_token": access_token,
        "refresh_token": refresh_token,
        "token_type": "bearer",
        "expires_in": settings.ACCESS_TOKEN_EXPIRE_MINUTES * 60,
    }


@router.post("/refresh", response_model=Token)
async def refresh_token(
    refresh_token: str = Body(..., embed=True),
    db: Annotated[AsyncSession, Depends(get_db)] = ...
):
    """Refresh access token."""
    from jose import jwt, JWTError

    try:
        payload = jwt.decode(
            refresh_token,
            settings.SECRET_KEY,
            algorithms=[settings.ALGORITHM],
        )

        if payload.get("type") != "refresh":
            raise HTTPException(status_code=401, detail="Invalid refresh token")

        user_id = payload.get("sub")
        user = await db.execute(select(User).where(User.id == int(user_id)))
        user = user.scalar_one_or_none()

        if not user or not user.is_active:
            raise HTTPException(status_code=401, detail="Invalid refresh token")

    except JWTError:
        raise HTTPException(status_code=401, detail="Invalid refresh token")

    access_token = await create_access_token(user)

    return {
        "access_token": access_token,
        "refresh_token": refresh_token,
        "token_type": "bearer",
        "expires_in": settings.ACCESS_TOKEN_EXPIRE_MINUTES * 60,
    }


@router.post("/logout")
async def logout(current_user: Annotated[User, Depends(get_current_active_user)]):
    """Logout endpoint."""
    # TODO: Invalidate tokens in Redis
    return Message(message="Successfully logged out")


@router.post("/register", response_model=UserResponse)
async def register(
    user_data: UserCreate,
    db: Annotated[AsyncSession, Depends(get_db)]
):
    """Register new user."""
    # Check if email exists
    result = await db.execute(select(User).where(User.email == user_data.email))
    if result.scalar_one_or_none():
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Email already registered"
        )

    # Check if username exists
    result = await db.execute(select(User).where(User.username == user_data.username))
    if result.scalar_one_or_none():
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Username already taken"
        )

    # Create user
    hashed_password = await hash_password(user_data.password)
    user = User(
        email=user_data.email,
        username=user_data.username,
        full_name=user_data.full_name,
        password_hash=hashed_password,
        phone=user_data.phone,
        department=user_data.department,
        designation=user_data.designation,
        role=user_data.role,
        is_verified=user_data.is_verified,
        is_superuser=user_data.is_superuser,
    )

    db.add(user)
    await db.commit()
    await db.refresh(user)

    return user


@router.post("/password-change", response_model=Message)
async def change_password(
    password_data: PasswordChange,
    current_user: Annotated[User, Depends(get_current_active_user)],
    db: Annotated[AsyncSession, Depends(get_db)]
):
    """Change user password."""
    if not await verify_password(password_data.current_password, current_user.password_hash):
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Current password is incorrect"
        )

    current_user.password_hash = await hash_password(password_data.new_password)
    await db.commit()

    return Message(
        message="Password changed successfully",
        detail="Your password has been updated"
    )


@router.get("/me", response_model=UserResponse)
async def get_current_user_info(
    current_user: Annotated[User, Depends(get_current_active_user)]
):
    """Get current user info."""
    return current_user


@router.get("/user/{user_id}", response_model=UserResponse)
async def get_user_by_id(
    user_id: int,
    db: Annotated[AsyncSession, Depends(get_db)],
    current_user: Annotated[User, Depends(get_current_active_user)]
):
    """Get user by ID."""
    user = await db.execute(select(User).where(User.id == user_id))
    user = user.scalar_one_or_none()

    if not user:
        raise HTTPException(status_code=404, detail="User not found")

    return user


@router.put("/password-reset", response_model=Message)
async def request_password_reset(
    email: str,
    db: Annotated[AsyncSession, Depends(get_db)]
):
    """Request password reset."""
    user = await db.execute(select(User).where(User.email == email))
    user = user.scalar_one_or_none()

    if user:
        user.reset_password_token = "token_" + str(user.id)
        user.reset_password_expiry = datetime.now(timezone.utc) + timedelta(hours=2)
        await db.commit()

        # TODO: Send email with reset link

    return Message(
        message="If the email exists, a reset link has been sent",
        detail="Password reset email sent"
    )


@router.post("/password-reset/confirm", response_model=Message)
async def confirm_password_reset(
    token: str,
    new_password: str,
    db: Annotated[AsyncSession, Depends(get_db)]
):
    """Confirm password reset."""
    user = await db.execute(
        select(User).where(
            and_(
                User.reset_password_token == token,
                User.reset_password_expiry > datetime.now(timezone.utc)
            )
        )
    )
    user = user.scalar_one_or_none()

    if not user:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Invalid or expired reset token"
        )

    user.password_hash = await hash_password(new_password)
    user.reset_password_token = None
    user.reset_password_expiry = None
    await db.commit()

    return Message(
        message="Password reset successfully",
        detail="Your password has been updated"
    )