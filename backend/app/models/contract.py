"""Contract model."""
from datetime import datetime
from enum import Enum
from typing import Optional, List

from sqlalchemy import Column, Integer, String, DateTime, Enum as SAEnum, ForeignKey, Text, Float, Boolean, JSON
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func

from app.models.base import BaseModel


class ContractStatus(str, Enum):
    """Contract status enumeration."""
    DRAFT = "draft"
    ACTIVE = "active"
    SUSPENDED = "suspended"
    TERMINATED = "terminated"
    COMPLETED = "completed"
    EXPIRED = "expired"


class ContractType(str, Enum):
    """Contract type enumeration."""
    SERVICE_AGREEMENT = "service_agreement"
    MAINTENANCE = "maintenance"
    CONSULTING = "consulting"
    RENTAL = "rental"
    PARTNERSHIP = "partnership"
    DISTRIBUTION = "distribution"
    OTHER = "other"


class Contract(BaseModel):
    """Contract model for customer agreements."""

    # Contract info
    number = Column(String(100), unique=True, nullable=False, index=True)
    title = Column(String(255), nullable=False)
    type = Column(SAEnum(ContractType), default=ContractType.SERVICE_AGREEMENT, nullable=False)
    status = Column(SAEnum(ContractStatus), default=ContractStatus.DRAFT, nullable=False)

    # Parties
    customer_id = Column(Integer, ForeignKey("customer.id"), nullable=False)
    customer = relationship("Customer", foreign_keys=[customer_id], back_populates="contracts")

    counterparty_name = Column(String(255), nullable=True)
    counterparty_address = Column(JSON, nullable=True)
    counterparty_representative = Column(String(255), nullable=True)
    counterparty_representative_title = Column(String(255), nullable=True)

    # Dates
    start_date = Column(DateTime(timezone=True), nullable=True)
    end_date = Column(DateTime(timezone=True), nullable=True)
    signed_date = Column(DateTime(timezone=True), nullable=True)
    termination_date = Column(DateTime(timezone=True), nullable=True)
    auto_renew = Column(Boolean, default=False)
    renewal_term_months = Column(Integer, nullable=True)

    # Financial terms
    currency = Column(String(3), default="USD")
    total_value = Column(Float, nullable=True)
    payment_frequency = Column(String(50), nullable=True)  # monthly, quarterly, annually
    renewal_price = Column(Float, nullable=True)
    discount_percentage = Column(Float, default=0.0)

    # Service details
    scope_of_work = Column(JSON, nullable=True)  # [{description, frequency, duration}]
    deliverables = Column(JSON, nullable=True)
    service_level_agreement = Column(JSON, nullable=True)
    response_time_hours = Column(Integer, nullable=True)
    availability = Column(String(100), nullable=True)  # 24/7, business hours, custom

    # Pricing structure
    pricing_type = Column(String(50), default="fixed")  # fixed, variable, hybrid
    pricing_details = Column(JSON, nullable=True)
    minimum_commitment = Column(Float, default=0.0)
    variable_calculation = Column(JSON, nullable=True)

    # Milestones
    milestones = Column(JSON, nullable=True)  # [{name, due_date, amount, status}]
    milestone_completion_rate = Column(Float, default=0.0)

    # Payment schedule
    payment_schedule = Column(JSON, nullable=True)  # [{date, amount, status}]
    next_payment_date = Column(DateTime(timezone=True), nullable=True)

    # Termination
    termination_notice_days = Column(Integer, default=30)
    early_termination_fee = Column(Float, default=0.0)

    # Documents
    pdf_path = Column(String(500), nullable=True)
    attachments = Column(JSON, nullable=True)

    # Terms and conditions
    terms_and_conditions = Column(JSON, nullable=True)
    special_clauses = Column(JSON, nullable=True)

    # Status tracking
    was_signed = Column(Boolean, default=False)
    signed_by_customer = Column(Boolean, default=False)
    signed_by_counterparty = Column(Boolean, default=False)

    # Notifications
    reminder_days_before_end = Column(JSON, default=[30, 15, 7])  # Store as JSON array for SQLite compatibility

    # Metadata
    reference_number = Column(String(100), nullable=True)
    internal_notes = Column(Text, nullable=True)

    # Created by
    created_by_id = Column(Integer, ForeignKey("user.id"), nullable=True)
    created_by = relationship("User", foreign_keys=[created_by_id])

    # Updated by
    updated_by_id = Column(Integer, ForeignKey("user.id"), nullable=True)
    updated_by = relationship("User", foreign_keys=[updated_by_id])

    # Relationships
    contract_items = relationship("ContractItem", back_populates="contract", cascade="all, delete-orphan")


class ContractItem(BaseModel):
    """Contract line item model."""

    contract_id = Column(Integer, ForeignKey("contract.id"), nullable=False)
    contract = relationship("Contract", foreign_keys=[contract_id], back_populates="contract_items")

    description = Column(String(500), nullable=False)
    quantity = Column(Float, default=1.0)
    unit_price = Column(Float, default=0.0)
    tax_rate = Column(Float, default=0.0)
    total = Column(Float, default=0.0)
    sort_order = Column(Integer, default=0)
    is_required = Column(Boolean, default=True)
    is_milestone = Column(Boolean, default=False)
    due_date = Column(DateTime(timezone=True), nullable=True)