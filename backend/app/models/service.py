"""Service model."""
from datetime import datetime
from enum import Enum
from typing import Optional, List
from sqlalchemy import Column, Integer, String, DateTime, Float, Boolean, JSON, Text, ForeignKey, func, Table
from sqlalchemy.orm import relationship

from app.models.base import BaseModel


class ServiceStatus(str, Enum):
    """Service status enumeration."""
    SCHEDULED = "scheduled"
    IN_PROGRESS = "in_progress"
    COMPLETED = "completed"
    CANCELLED = "cancelled"
    ON_HOLD = "on_hold"


class ServiceType(str, Enum):
    """Service type enumeration."""
    INSTALLATION = "installation"
    MAINTENANCE = "maintenance"
    REPAIR = "repair"
    UPGRADE = "upgrade"
    CONSULTATION = "consultation"
    OTHER = "other"


class Priority(str, Enum):
    """Service priority enumeration."""
    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"
    URGENT = "urgent"


# Association table for many-to-many relationship between services and technicians
TechnicianAssignment = Table(
    "service_technician_assignment",
    BaseModel.metadata,
    Column("service_id", Integer, ForeignKey("service.id"), primary_key=True),
    Column("technician_id", Integer, ForeignKey("user.id"), primary_key=True),
    Column("assigned_at", DateTime(timezone=True), default=datetime.utcnow),
    Column("notes", Text, nullable=True),
)


class ServiceItem(BaseModel):
    """Service item model for individual items within a service."""
    __tablename__ = "service_item"

    service_id = Column(Integer, ForeignKey("service.id"), nullable=False)
    service = relationship("Service", foreign_keys=[service_id], back_populates="service_items")

    name = Column(String(255), nullable=False)
    description = Column(Text, nullable=True)
    quantity = Column(Float, default=1.0)
    unit_price = Column(Float, default=0.0)
    total_price = Column(Float, default=0.0)
    is_taxable = Column(Boolean, default=True)
    tax_rate = Column(Float, default=0.0)
    tax_amount = Column(Float, default=0.0)

    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())


class Service(BaseModel):
    """Service model for customer services."""
    __tablename__ = "service"

    # Service info
    title = Column(String(255), nullable=False)
    description = Column(Text, nullable=True)
    type = Column(String(50), nullable=False)  # installation, repair, maintenance, etc.
    status = Column(String(50), default=ServiceStatus.SCHEDULED, nullable=False)
    priority = Column(String(50), default=Priority.MEDIUM, nullable=False)
    is_active = Column(Boolean, default=True)

    # Customer info
    customer_id = Column(Integer, ForeignKey("customer.id"), nullable=False)
    customer = relationship("Customer", back_populates="services")

    # Assignment
    assigned_to_id = Column(Integer, ForeignKey("user.id"), nullable=True)
    assigned_to_user = relationship("User", foreign_keys=[assigned_to_id], back_populates="services")

    # Technicians (many-to-many)
    technicians = relationship(
        "User",
        secondary=TechnicianAssignment,
        backref="assigned_services",
    )

    # Scheduling
    scheduled_at = Column(DateTime(timezone=True), nullable=True)
    started_at = Column(DateTime(timezone=True), nullable=True)
    completed_at = Column(DateTime(timezone=True), nullable=True)
    due_date = Column(DateTime(timezone=True), nullable=True)

    # Location
    service_address = Column(JSON, nullable=True)
    location_type = Column(String(50), nullable=True)  # customer_address, on_site, remote

    # Pricing and billing
    estimate_amount = Column(Float, nullable=True)
    actual_amount = Column(Float, nullable=True)
    currency = Column(String(3), default="USD")

    # Custom fields
    custom_fields = Column(JSON, nullable=True)

    # Tracking
    created_by_id = Column(Integer, ForeignKey("user.id"), nullable=True)
    created_by = relationship("User", foreign_keys=[created_by_id])
    updated_by_id = Column(Integer, ForeignKey("user.id"), nullable=True)
    updated_by = relationship("User", foreign_keys=[updated_by_id])

    # Notes and documents
    notes = Column(Text, nullable=True)
    attachments = Column(JSON, nullable=True)  # List of file paths/URLs

    # Relationships
    service_items = relationship("ServiceItem", back_populates="service", cascade="all, delete-orphan")