"""Customer model."""
from datetime import datetime
from enum import Enum
from typing import Optional, List

from sqlalchemy import Column, Integer, String, DateTime, Enum as SAEnum, ForeignKey, Text, Float, Boolean, JSON
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func

from app.models.base import BaseModel


class CustomerStatus(str, Enum):
    """Customer status enumeration."""
    ACTIVE = "active"
    INACTIVE = "inactive"
    SUSPENDED = "suspended"
    PENDING = "pending"


class Customer(BaseModel):
    """Customer model for active clients."""

    # Basic info
    first_name = Column(String(100), nullable=False)
    last_name = Column(String(100), nullable=False)
    email = Column(String(255), nullable=True, index=True)
    phone = Column(String(20), nullable=True)
    whatsapp_number = Column(String(20), nullable=True)

    # Company info
    company_name = Column(String(255), nullable=True)
    tax_id = Column(String(100), nullable=True)
    industry = Column(String(100), nullable=True)
    company_size = Column(String(50), nullable=True)
    website = Column(String(255), nullable=True)

    # Address
    billing_address = Column(JSON, nullable=True)
    shipping_address = Column(JSON, nullable=True)

    # Customer details
    status = Column(SAEnum(CustomerStatus), default=CustomerStatus.ACTIVE, nullable=False)
    customer_type = Column(String(50), nullable=True)  # individual, business, government
    credit_limit = Column(Float, nullable=True)
    credit_terms = Column(String(100), nullable=True)
    preferred_contact = Column(String(50), nullable=True)  # email, phone, whatsapp

    # Tags and custom fields
    tags = Column(JSON, nullable=True)  # Store as JSON array for SQLite compatibility
    custom_fields = Column(JSON, nullable=True)

    # Assignment
    assigned_to_id = Column(Integer, ForeignKey("user.id"), nullable=True)
    assigned_to = relationship("User", foreign_keys=[assigned_to_id])

    # Created by
    created_by_id = Column(Integer, ForeignKey("user.id"), nullable=True)
    created_by = relationship("User", foreign_keys=[created_by_id])

    # Financial summary (denormalized for performance)
    total_revenue = Column(Float, default=0.0)
    total_invoices = Column(Integer, default=0)
    total_payments = Column(Float, default=0.0)
    outstanding_balance = Column(Float, default=0.0)

    # Communication preferences
    prefers_whatsapp = Column(Boolean, default=False)
    prefers_email = Column(Boolean, default=True)
    sms_notifications = Column(Boolean, default=False)

    # Relationships
    contacts = relationship("Contact", back_populates="customer", cascade="all, delete-orphan")
    services = relationship("Service", back_populates="customer", cascade="all, delete-orphan")
    invoices = relationship("Invoice", back_populates="customer", cascade="all, delete-orphan")
    contracts = relationship("Contract", back_populates="customer", cascade="all, delete-orphan")
    communications = relationship("Communication", back_populates="customer", cascade="all, delete-orphan")


class Contact(BaseModel):
    """Contact person model for customers."""

    customer_id = Column(Integer, ForeignKey("customer.id"), nullable=False)
    customer = relationship("Customer", foreign_keys=[customer_id], back_populates="contacts")

    first_name = Column(String(100), nullable=False)
    last_name = Column(String(100), nullable=False)
    email = Column(String(255), nullable=True)
    phone = Column(String(20), nullable=True)
    job_title = Column(String(100), nullable=True)
    department = Column(String(100), nullable=True)
    is_primary = Column(Boolean, default=False)
    is_active = Column(Boolean, default=True)
    notes = Column(Text, nullable=True)


class Communication(BaseModel):
    """Communication record model."""

    customer_id = Column(Integer, ForeignKey("customer.id"), nullable=False)
    customer = relationship("Customer", foreign_keys=[customer_id], back_populates="communications")

    channel = Column(String(50), nullable=False)  # email, phone, whatsapp, sms, meeting
    direction = Column(String(50), nullable=False)  # inbound, outbound
    subject = Column(String(255), nullable=True)
    content = Column(Text, nullable=True)
    sent_at = Column(DateTime(timezone=True), nullable=True)
    related_id = Column(Integer, nullable=True)  # ID of related record (lead, service, invoice)
    related_type = Column(String(50), nullable=True)  # lead, service, invoice
    created_by_id = Column(Integer, ForeignKey("user.id"), nullable=True)
    created_by = relationship("User", foreign_keys=[created_by_id])