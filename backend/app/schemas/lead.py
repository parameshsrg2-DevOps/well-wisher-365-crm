"""Lead Pydantic schemas."""
from datetime import datetime
from typing import Optional, List

from pydantic import BaseModel, Field

from app.schemas.common import Message
from app.models.lead import LeadStatus, LeadSource, LeadPriority


class LeadBase(BaseModel):
    """Base lead schema."""

    first_name: str = Field(..., max_length=100)
    last_name: str = Field(..., max_length=100)
    email: Optional[str] = Field(None, max_length=255)
    phone: Optional[str] = Field(None, max_length=20)
    company_name: Optional[str] = Field(None, max_length=255)
    title: Optional[str] = Field(None, max_length=255)
    industry: Optional[str] = Field(None, max_length=100)
    company_size: Optional[str] = Field(None, max_length=50)
    website: Optional[str] = Field(None, max_length=255)
    address: Optional[str] = None
    estimated_value: Optional[float] = Field(None, ge=0)
    notes: Optional[str] = None


class LeadCreate(LeadBase):
    """Lead creation schema."""

    source: LeadSource = LeadSource.WEBSITE
    priority: LeadPriority = LeadPriority.MEDIUM
    tags: Optional[List[str]] = Field(None, max_items=20)


class LeadUpdate(BaseModel):
    """Lead update schema."""

    first_name: Optional[str] = Field(None, max_length=100)
    last_name: Optional[str] = Field(None, max_length=100)
    email: Optional[str] = Field(None, max_length=255)
    phone: Optional[str] = Field(None, max_length=20)
    company_name: Optional[str] = Field(None, max_length=255)
    title: Optional[str] = Field(None, max_length=255)
    industry: Optional[str] = Field(None, max_length=100)
    company_size: Optional[str] = Field(None, max_length=50)
    website: Optional[str] = Field(None, max_length=255)
    address: Optional[str] = None
    status: Optional[LeadStatus] = None
    source: Optional[LeadSource] = None
    priority: Optional[LeadPriority] = None
    estimated_value: Optional[float] = Field(None, ge=0)
    probability: Optional[int] = Field(None, ge=0, le=100)
    notes: Optional[str] = None
    tags: Optional[List[str]] = Field(None, max_items=20)
    assigned_to_id: Optional[int] = None
    is_hot_lead: Optional[bool] = None
    lead_score: Optional[int] = Field(None, ge=0, le=100)
    next_contact_date: Optional[datetime] = None


class LeadResponse(LeadBase):
    """Lead response schema."""

    id: int
    status: LeadStatus
    source: LeadSource
    priority: LeadPriority
    probability: int = 0
    lead_score: int = 0
    is_hot_lead: bool = False
    assigned_to_id: Optional[int] = None
    created_by_id: Optional[int] = None
    created_at: Optional[datetime] = None
    updated_at: Optional[datetime] = None
    last_contact_date: Optional[datetime] = None
    next_contact_date: Optional[datetime] = None
    first_contact_at: Optional[datetime] = None
    qualified_at: Optional[datetime] = None
    won_at: Optional[datetime] = None

    class Config:
        from_attributes = True


class LeadFilters(BaseModel):
    """Lead filter parameters."""

    search: Optional[str] = None
    status: Optional[LeadStatus] = None
    source: Optional[LeadSource] = None
    priority: Optional[LeadPriority] = None
    assigned_to: Optional[int] = None
    is_active: Optional[bool] = None
    is_hot_lead: Optional[bool] = None


class LeadSorting(BaseModel):
    """Lead sorting parameters."""

    sort_by: str = "created_at"
    sort_order: str = "desc"


class LeadStatusUpdate(BaseModel):
    """Lead status update schema."""

    status: LeadStatus = Field(..., description="New lead status")


class LeadStats(BaseModel):
    """Lead statistics."""

    total: int
    new_leads: int
    contacted: int
    qualified: int
    proposal: int
    negotiation: int
    closed_won: int
    closed_lost: int
    by_source: dict
    by_priority: dict