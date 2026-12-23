"""User model."""
from datetime import datetime
from enum import Enum
from typing import Optional, List

from sqlalchemy import Column, Integer, String, Boolean, DateTime, Enum as SAEnum, ForeignKey, Text
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from passlib.context import CryptContext

from app.models.base import Base, BaseModel

# Password hashing context
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")


class UserRole(str, Enum):
    """User roles enumeration."""
    ADMIN = "admin"
    MANAGER = "manager"
    TECHNICIAN = "technician"
    CUSTOMER_SERVICE = "customer_service"
    ACCOUNTANT = "accountant"
    DELIVERER = "deliverer"
    VIEWER = "viewer"


class UserStatus(str, Enum):
    """User status enumeration."""
    ACTIVE = "active"
    INACTIVE = "inactive"
    SUSPENDED = "suspended"
    PENDING = "pending"


class User(Base):
    """User model for authentication and authorization."""

    __tablename__ = "user"

    id = Column(Integer, primary_key=True, autoincrement=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now(), nullable=False)
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())
    is_active = Column(Boolean, default=True, nullable=False)

    email = Column(String(255), unique=True, nullable=False, index=True)
    username = Column(String(100), unique=True, nullable=False, index=True)
    full_name = Column(String(255), nullable=False)
    password_hash = Column(String(255), nullable=False)

    # Role-based access control
    role = Column(SAEnum(UserRole), default=UserRole.VIEWER, nullable=False)
    status = Column(SAEnum(UserStatus), default=UserStatus.ACTIVE, nullable=False)

    # Personal info
    phone = Column(String(20), nullable=True)
    avatar_url = Column(String(500), nullable=True)

    # Company info
    department = Column(String(100), nullable=True)
    designation = Column(String(100), nullable=True)

    # Authentication
    is_verified = Column(Boolean, default=False)
    is_superuser = Column(Boolean, default=False)

    # Password reset
    reset_password_token = Column(String(255), nullable=True)
    reset_password_expiry = Column(DateTime(timezone=True), nullable=True)

    # Email verification
    email_verified_at = Column(DateTime(timezone=True), nullable=True)
    verification_token = Column(String(255), nullable=True)

    # Last login
    last_login_at = Column(DateTime(timezone=True), nullable=True)
    last_login_ip = Column(String(45), nullable=True)

    # Notifications
    notifications_enabled = Column(Boolean, default=True)
    email_notifications = Column(Boolean, default=True)
    sms_notifications = Column(Boolean, default=False)

    # No created_by_id / updated_by_id columns - they are not needed for User table
    # (User table doesn't track who created/updated each user record)

    leads = relationship("Lead", foreign_keys="Lead.assigned_to_id", back_populates="assigned_to_user", lazy="selectin")
    services = relationship("Service", foreign_keys="Service.assigned_to_id", back_populates="assigned_to_user", lazy="selectin")
    invoices = relationship("Invoice", foreign_keys="Invoice.created_by_id", lazy="selectin")

    def check_password(self, password: str) -> bool:
        """Verify a password against the stored hash."""
        return pwd_context.verify(password, self.password_hash)

    @classmethod
    def hash_password(cls, password: str) -> str:
        """Hash a password for storage."""
        return pwd_context.hash(password)


class Permission(BaseModel):
    """Permission model for RBAC."""

    name = Column(String(100), unique=True, nullable=False)
    description = Column(Text, nullable=True)
    resource = Column(String(100), nullable=False)
    action = Column(String(100), nullable=False)
    role = Column(SAEnum(UserRole), nullable=False)

    __tablename__ = "permission"


class Role(BaseModel):
    """Role model for RBAC."""

    name = Column(String(100), unique=True, nullable=False)
    description = Column(Text, nullable=True)

    __tablename__ = "role"


class RolePermission(BaseModel):
    """Many-to-many relationship between roles and permissions."""

    role_id = Column(Integer, ForeignKey("role.id"), nullable=False)
    permission_id = Column(Integer, ForeignKey("permission.id"), nullable=False)

    __tablename__ = "role_permission"