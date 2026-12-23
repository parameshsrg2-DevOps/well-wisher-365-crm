"""Lead model."""
from datetime import datetime
from enum import Enum
from typing import Optional, List

from sqlalchemy import Column, Integer, String, DateTime, Enum as SAEnum, ForeignKey, Text, Float, Boolean, JSON
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func

from app.models.base import BaseModel


class LeadStatus(str, Enum):
    """Lead status enumeration."""
    NEW = "new"
    CONTACTED = "contacted"
    QUALIFIED = "qualified"
    PROPOSAL = "proposal"
    NEGOTIATION = "negotiation"
    CLOSED_WON = "closed_won"
    CLOSED_LOST = "closed_lost"
    INACTIVE = "inactive"


class LeadSource(str, Enum):
    """Lead source enumeration."""
    WEBSITE = "website"
    REFERRAL = "referral"
    PHONE = "phone"
    EMAIL = "email"
    SOCIAL_MEDIA = "social_media"
    EVENT = "event"
    ADVERTISING = "advertising"
    PARTNER = "partner"
    OTHER = "other"


class LeadPriority(str, Enum):
    """Lead priority enumeration."""
    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"
    URGENT = "urgent"


class Lead(BaseModel):
    """Lead model for potential customers."""

    # Basic info
    first_name = Column(String(100), nullable=False)
    last_name = Column(String(100), nullable=False)
    email = Column(String(255), nullable=True, index=True)
    phone = Column(String(20), nullable=True)
    company_name = Column(String(255), nullable=True)

    # Lead details
    title = Column(String(255), nullable=True)
    industry = Column(String(100), nullable=True)
    company_size = Column(String(50), nullable=True)
    website = Column(String(255), nullable=True)
    address = Column(Text, nullable=True)

    # Lead tracking
    status = Column(SAEnum(LeadStatus), default=LeadStatus.NEW, nullable=False)
    source = Column(SAEnum(LeadSource), default=LeadSource.WEBSITE, nullable=False)
    priority = Column(SAEnum(LeadPriority), default=LeadPriority.MEDIUM, nullable=False)

    # Lead value
    estimated_value = Column(Float, nullable=True)
    probability = Column(Integer, default=0, nullable=True)  # Percentage 0-100

    # Communication
    notes = Column(Text, nullable=True)
    last_contact_date = Column(DateTime(timezone=True), nullable=True)
    next_contact_date = Column(DateTime(timezone=True), nullable=True)

    # Tags and custom fields
    tags = Column(JSON, nullable=True)  # Store as JSON array for SQLite compatibility
    custom_fields = Column(JSON, nullable=True)

    # Assignment
    assigned_to_id = Column(Integer, ForeignKey("user.id"), nullable=True)
    assigned_to_user = relationship("User", foreign_keys=[assigned_to_id], back_populates="leads")

    # Created by
    created_by_id = Column(Integer, ForeignKey("user.id"), nullable=True)
    created_by = relationship("User", foreign_keys=[created_by_id])

    # Engagement tracking
    is_hot_lead = Column(Boolean, default=False)
    lead_score = Column(Integer, default=0)

    # Timeline
    first_contact_at = Column(DateTime(timezone=True), nullable=True)
    qualified_at = Column(DateTime(timezone=True), nullable=True)
    won_at = Column(DateTime(timezone=True), nullable=True)

    # Relationships
    activities = relationship("Activity", back_populates="lead", cascade="all, delete-orphan")
    attachments = relationship("Attachment", back_populates="lead", cascade="all, delete-orphan")


class Activity(BaseModel):
    """Activity model for lead tracking."""

    lead_id = Column(Integer, ForeignKey("lead.id"), nullable=False)
    lead = relationship("Lead", foreign_keys=[lead_id], back_populates="activities")

    activity_type = Column(String(50), nullable=False)  # call, email, meeting, etc.
    title = Column(String(255), nullable=False)
    description = Column(Text, nullable=True)
    scheduled_at = Column(DateTime(timezone=True), nullable=True)
    completed_at = Column(DateTime(timezone=True), nullable=True)
    duration_minutes = Column(Integer, nullable=True)
    outcome = Column(String(100), nullable=True)
    is_completed = Column(Boolean, default=False)


class Attachment(BaseModel):
    """Attachment model for leads."""

    lead_id = Column(Integer, ForeignKey("lead.id"), nullable=False)
    lead = relationship("Lead", foreign_keys=[lead_id], back_populates="attachments")

    filename = Column(String(255), nullable=False)
    file_path = Column(String(500), nullable=False)
    file_size = Column(Integer, nullable=True)
    mime_type = Column(String(100), nullable=True)
    uploaded_by_id = Column(Integer, ForeignKey("user.id"), nullable=True)
    uploaded_by = relationship("User", foreign_keys=[uploaded_by_id])