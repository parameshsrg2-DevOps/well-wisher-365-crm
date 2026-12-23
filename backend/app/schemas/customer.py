"""Customer schemas."""
from datetime import datetime
from typing import Optional, List, Any

from pydantic import BaseModel, EmailStr, Field, field_validator


class CustomerBase(BaseModel):
    """Base customer schema."""
    first_name: str = Field(..., max_length=100)
    last_name: str = Field(..., max_length=100)
    email: Optional[EmailStr] = Field(None, max_length=255)
    phone: Optional[str] = Field(None, max_length=20)
    whatsapp_number: Optional[str] = Field(None, max_length=20)
    company_name: Optional[str] = Field(None, max_length=255)
    tax_id: Optional[str] = Field(None, max_length=100)
    industry: Optional[str] = Field(None, max_length=100)
    company_size: Optional[str] = Field(None, max_length=50)
    website: Optional[str] = Field(None, max_length=255)
    customer_type: Optional[str] = Field(None, max_length=50)
    credit_limit: Optional[float] = Field(None, ge=0)
    credit_terms: Optional[str] = Field(None, max_length=100)
    preferred_contact: Optional[str] = Field(None, max_length=50)
    tags: Optional[List[str]] = Field(None)
    custom_fields: Optional[dict[str, Any]] = None
    prefers_whatsapp: bool = False
    prefers_email: bool = True
    sms_notifications: bool = False

    @field_validator('website')
    @classmethod
    def validate_website(cls, v: Optional[str]) -> Optional[str]:
        if v and not v.startswith(('http://', 'https://')):
            v = f'https://{v}'
        return v


class CustomerCreate(CustomerBase):
    """Schema for creating a customer."""
    pass


class CustomerUpdate(BaseModel):
    """Schema for updating a customer."""
    first_name: Optional[str] = Field(None, max_length=100)
    last_name: Optional[str] = Field(None, max_length=100)
    email: Optional[EmailStr] = Field(None, max_length=255)
    phone: Optional[str] = Field(None, max_length=20)
    whatsapp_number: Optional[str] = Field(None, max_length=20)
    company_name: Optional[str] = Field(None, max_length=255)
    tax_id: Optional[str] = Field(None, max_length=100)
    industry: Optional[str] = Field(None, max_length=100)
    company_size: Optional[str] = Field(None, max_length=50)
    website: Optional[str] = Field(None, max_length=255)
    customer_type: Optional[str] = Field(None, max_length=50)
    credit_limit: Optional[float] = Field(None, ge=0)
    credit_terms: Optional[str] = Field(None, max_length=100)
    preferred_contact: Optional[str] = Field(None, max_length=50)
    tags: Optional[List[str]] = Field(None)
    custom_fields: Optional[dict[str, Any]] = None
    billing_address: Optional[dict[str, Any]] = None
    shipping_address: Optional[dict[str, Any]] = None
    status: Optional[str] = Field(None, pattern='^(active|inactive|suspended|pending)$')
    prefers_whatsapp: Optional[bool] = None
    prefers_email: Optional[bool] = None
    sms_notifications: Optional[bool] = None


class ContactCreate(BaseModel):
    """Schema for creating a contact."""
    first_name: str = Field(..., max_length=100)
    last_name: str = Field(..., max_length=100)
    email: Optional[EmailStr] = Field(None, max_length=255)
    phone: Optional[str] = Field(None, max_length=20)
    job_title: Optional[str] = Field(None, max_length=100)
    department: Optional[str] = Field(None, max_length=100)
    is_primary: bool = False
    notes: Optional[str] = None


class ContactUpdate(BaseModel):
    """Schema for updating a contact."""
    first_name: Optional[str] = Field(None, max_length=100)
    last_name: Optional[str] = Field(None, max_length=100)
    email: Optional[EmailStr] = Field(None, max_length=255)
    phone: Optional[str] = Field(None, max_length=20)
    job_title: Optional[str] = Field(None, max_length=100)
    department: Optional[str] = Field(None, max_length=100)
    is_primary: Optional[bool] = None
    is_active: Optional[bool] = None
    notes: Optional[str] = None


class CustomerResponse(BaseModel):
    """Schema for customer response."""
    id: int
    first_name: str
    last_name: str
    email: Optional[EmailStr] = None
    phone: Optional[str] = None
    whatsapp_number: Optional[str] = None
    company_name: Optional[str] = None
    tax_id: Optional[str] = None
    industry: Optional[str] = None
    company_size: Optional[str] = None
    website: Optional[str] = None
    customer_type: Optional[str] = None
    credit_limit: Optional[float] = None
    credit_terms: Optional[str] = None
    preferred_contact: Optional[str] = None
    tags: Optional[List[str]] = None
    custom_fields: Optional[dict[str, Any]] = None
    billing_address: Optional[dict[str, Any]] = None
    shipping_address: Optional[dict[str, Any]] = None
    status: str
    prefers_whatsapp: bool
    prefers_email: bool
    sms_notifications: bool
    total_revenue: float
    total_invoices: int
    total_payments: float
    outstanding_balance: float
    assigned_to_id: Optional[int] = None
    is_active: bool
    created_at: datetime
    updated_at: Optional[datetime] = None
    created_by_id: Optional[int] = None

    class Config:
        from_attributes = True


class ContactResponse(BaseModel):
    """Schema for contact response."""
    id: int
    customer_id: int
    first_name: str
    last_name: str
    email: Optional[EmailStr] = None
    phone: Optional[str] = None
    job_title: Optional[str] = None
    department: Optional[str] = None
    is_primary: bool
    is_active: bool
    notes: Optional[str] = None
    created_at: datetime
    updated_at: Optional[datetime] = None

    class Config:
        from_attributes = True