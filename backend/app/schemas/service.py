"""Service schemas."""
from datetime import datetime
from typing import Optional, List, Any

from pydantic import BaseModel, Field, field_validator


class ServiceItemBase(BaseModel):
    """Base service item schema."""
    name: str = Field(..., max_length=255)
    description: Optional[str] = Field(None)
    quantity: float = Field(default=1.0, gt=0)
    unit_price: float = Field(default=0.0, ge=0)
    total_price: Optional[float] = Field(default=0.0, ge=0)
    is_taxable: bool = True
    tax_rate: float = Field(default=0.0, ge=0)


class ServiceItemCreate(ServiceItemBase):
    """Schema for creating a service item."""
    pass


class ServiceItemUpdate(BaseModel):
    """Schema for updating a service item."""
    name: Optional[str] = Field(None, max_length=255)
    description: Optional[str] = Field(None)
    quantity: Optional[float] = Field(None, gt=0)
    unit_price: Optional[float] = Field(None, ge=0)
    total_price: Optional[float] = Field(None, ge=0)
    is_taxable: Optional[bool] = None
    tax_rate: Optional[float] = Field(None, ge=0)


class ServiceItemResponse(BaseModel):
    """Schema for service item response."""
    id: int
    service_id: int
    name: str
    description: Optional[str] = None
    quantity: float
    unit_price: float
    total_price: float
    is_taxable: bool
    tax_rate: float
    created_at: datetime
    updated_at: Optional[datetime] = None

    class Config:
        from_attributes = True


class ServiceBase(BaseModel):
    """Base service schema."""
    title: str = Field(..., max_length=255)
    description: Optional[str] = Field(None)
    type: str = Field(..., max_length=50)
    status: Optional[str] = Field(None, pattern='^(scheduled|in_progress|completed|cancelled|on_hold)$')
    priority: Optional[str] = Field(None, pattern='^(low|medium|high|urgent)$')
    customer_id: int
    assigned_to_id: Optional[int] = None
    technician_ids: Optional[List[int]] = None
    scheduled_at: Optional[datetime] = None
    due_date: Optional[datetime] = None
    service_address: Optional[dict[str, Any]] = None
    location_type: Optional[str] = Field(None, max_length=50)
    estimate_amount: Optional[float] = Field(None, ge=0)
    actual_amount: Optional[float] = Field(None, ge=0)
    currency: str = "USD"
    custom_fields: Optional[dict[str, Any]] = None
    notes: Optional[str] = None
    attachments: Optional[List[str]] = None

    @field_validator('scheduled_at', 'due_date', mode='before')
    @classmethod
    def parse_datetime(cls, v):
        if isinstance(v, str):
            return datetime.fromisoformat(v.replace('Z', '+00:00'))
        return v


class ServiceCreate(ServiceBase):
    """Schema for creating a service."""
    pass


class ServiceUpdate(BaseModel):
    """Schema for updating a service."""
    title: Optional[str] = Field(None, max_length=255)
    description: Optional[str] = Field(None)
    type: Optional[str] = Field(None, max_length=50)
    status: Optional[str] = Field(None, pattern='^(scheduled|in_progress|completed|cancelled|on_hold)$')
    priority: Optional[str] = Field(None, pattern='^(low|medium|high|urgent)$')
    customer_id: Optional[int] = None
    assigned_to_id: Optional[int] = None
    technician_ids: Optional[List[int]] = None
    scheduled_at: Optional[datetime] = None
    started_at: Optional[datetime] = None
    completed_at: Optional[datetime] = None
    due_date: Optional[datetime] = None
    service_address: Optional[dict[str, Any]] = None
    location_type: Optional[str] = Field(None, max_length=50)
    estimate_amount: Optional[float] = Field(None, ge=0)
    actual_amount: Optional[float] = Field(None, ge=0)
    currency: Optional[str] = Field(None, max_length=3)
    custom_fields: Optional[dict[str, Any]] = None
    notes: Optional[str] = None
    attachments: Optional[List[str]] = None


class ServiceResponse(BaseModel):
    """Schema for service response."""
    id: int
    title: str
    description: Optional[str] = None
    type: str
    status: str
    priority: str
    customer_id: int
    assigned_to_id: Optional[int] = None
    scheduled_at: Optional[datetime] = None
    started_at: Optional[datetime] = None
    completed_at: Optional[datetime] = None
    due_date: Optional[datetime] = None
    service_address: Optional[dict[str, Any]] = None
    location_type: Optional[str] = None
    estimate_amount: Optional[float] = None
    actual_amount: Optional[float] = None
    currency: str
    custom_fields: Optional[dict[str, Any]] = None
    notes: Optional[str] = None
    attachments: Optional[List[str]] = None
    is_active: bool
    created_at: datetime
    updated_at: Optional[datetime] = None
    created_by_id: Optional[int] = None
    updated_by_id: Optional[int] = None

    class Config:
        from_attributes = True