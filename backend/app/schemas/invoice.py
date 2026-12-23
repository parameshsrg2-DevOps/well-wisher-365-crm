"""Invoice schemas."""
from datetime import datetime
from typing import Optional, List, Any, Dict

from pydantic import BaseModel, Field, field_validator


class InvoiceItemBase(BaseModel):
    """Base invoice item schema."""
    description: str = Field(..., max_length=500)
    quantity: float = Field(default=1.0, gt=0)
    unit_price: float = Field(default=0.0, ge=0)
    tax_rate: float = Field(default=0.0, ge=0, le=100)
    tax_amount: float = Field(default=0.0, ge=0)
    discount_rate: float = Field(default=0.0, ge=0, le=100)
    discount_amount: float = Field(default=0.0, ge=0)
    total: float = Field(default=0.0, ge=0)
    service_item_id: Optional[int] = None
    sort_order: int = 0


class InvoiceItemCreate(InvoiceItemBase):
    """Schema for creating an invoice item."""
    pass


class InvoiceItemUpdate(BaseModel):
    """Schema for updating an invoice item."""
    description: Optional[str] = Field(None, max_length=500)
    quantity: Optional[float] = Field(None, gt=0)
    unit_price: Optional[float] = Field(None, ge=0)
    tax_rate: Optional[float] = Field(None, ge=0, le=100)
    tax_amount: Optional[float] = Field(None, ge=0)
    discount_rate: Optional[float] = Field(None, ge=0, le=100)
    discount_amount: Optional[float] = Field(None, ge=0)
    total: Optional[float] = Field(None, ge=0)
    service_item_id: Optional[int] = None
    sort_order: Optional[int] = None


class InvoiceItemResponse(BaseModel):
    """Schema for invoice item response."""
    id: int
    invoice_id: int
    description: str
    quantity: float
    unit_price: float
    tax_rate: float
    tax_amount: float
    discount_rate: float
    discount_amount: float
    total: float
    service_item_id: Optional[int] = None
    sort_order: int
    created_at: datetime
    updated_at: Optional[datetime] = None

    class Config:
        from_attributes = True


class InvoiceBase(BaseModel):
    """Base invoice schema."""
    customer_id: int
    service_id: Optional[int] = None
    prefix: str = Field(default="INV", max_length=10)
    suffix: Optional[str] = Field(None, max_length=10)
    type: str = Field(default="invoice", pattern='^(invoice|quote|proforma)$')
    issue_date: Optional[datetime] = None
    due_date: Optional[datetime] = None
    payment_terms: str = Field(default="Net 30", max_length=100)
    items: Optional[List[InvoiceItemCreate]] = Field(default_factory=list)
    subtotal: Optional[float] = Field(None, ge=0)
    tax_rate: float = Field(default=0.0, ge=0, le=100)
    tax_type: Optional[str] = Field(None, max_length=50)
    tax_included: bool = False
    currency: str = Field(default="USD", max_length=3)
    exchange_rate: float = Field(default=1.0, gt=0)
    shipping_fee: float = Field(default=0.0, ge=0)
    other_charges: Optional[Dict[str, Any]] = None
    notes: Optional[str] = None
    terms_and_conditions: Optional[str] = Field(None)
    reference_number: Optional[str] = Field(None, max_length=100)
    po_number: Optional[str] = Field(None, max_length=100)
    send_reminder: bool = True
    reminder_days: Optional[List[int]] = Field(default=[7, 14, 21])


class InvoiceCreate(InvoiceBase):
    """Schema for creating an invoice."""
    number: Optional[str] = None


class InvoiceUpdate(BaseModel):
    """Schema for updating an invoice."""
    customer_id: Optional[int] = None
    service_id: Optional[int] = None
    prefix: Optional[str] = Field(None, max_length=10)
    suffix: Optional[str] = Field(None, max_length=10)
    type: Optional[str] = Field(None, pattern='^(invoice|quote|proforma)$')
    issue_date: Optional[datetime] = None
    due_date: Optional[datetime] = None
    payment_terms: Optional[str] = Field(None, max_length=100)
    items: Optional[List[InvoiceItemCreate]] = None
    subtotal: Optional[float] = Field(None, ge=0)
    tax_rate: Optional[float] = Field(None, ge=0, le=100)
    tax_type: Optional[str] = Field(None, max_length=50)
    tax_included: Optional[bool] = None
    currency: Optional[str] = Field(None, max_length=3)
    exchange_rate: Optional[float] = Field(None, gt=0)
    shipping_fee: Optional[float] = Field(None, ge=0)
    other_charges: Optional[Dict[str, Any]] = None
    notes: Optional[str] = None
    terms_and_conditions: Optional[str] = Field(None)
    reference_number: Optional[str] = Field(None, max_length=100)
    po_number: Optional[str] = Field(None, max_length=100)
    cancellation_reason: Optional[str] = Field(None)
    send_reminder: Optional[bool] = None
    reminder_days: Optional[List[int]] = None


class PaymentCreate(BaseModel):
    """Schema for creating a payment."""
    invoice_id: int
    amount: float = Field(..., gt=0)
    method: str = Field(..., pattern='^(cash|card|bank_transfer|pix|check|cheque|app_payment|other)$')
    reference: Optional[str] = Field(None, max_length=255)
    notes: Optional[str] = Field(None)


class PaymentUpdate(BaseModel):
    """Schema for updating a payment."""
    amount: Optional[float] = Field(None, gt=0)
    method: Optional[str] = Field(None, pattern='^(cash|card|bank_transfer|pix|check|cheque|app_payment|other)$')
    reference: Optional[str] = Field(None, max_length=255)
    notes: Optional[str] = Field(None)


class PaymentResponse(BaseModel):
    """Schema for payment response."""
    id: int
    invoice_id: int
    amount: float
    method: str
    reference: Optional[str] = None
    notes: Optional[str] = None
    received_by_id: Optional[int] = None
    received_at: datetime
    created_at: datetime
    updated_at: Optional[datetime] = None

    class Config:
        from_attributes = True


class InvoiceResponse(BaseModel):
    """Schema for invoice response."""
    id: int
    number: str
    prefix: str
    suffix: Optional[str] = None
    type: str
    status: str
    customer_id: int
    service_id: Optional[int] = None
    issue_date: Optional[datetime] = None
    due_date: Optional[datetime] = None
    payment_terms: str
    items: Optional[List[Dict[str, Any]]] = None
    subtotal: float
    tax_amount: float
    discount_amount: float
    total_amount: float
    amount_paid: float
    amount_due: float
    tax_rate: float
    tax_type: Optional[str] = None
    tax_included: bool
    currency: str
    exchange_rate: float
    shipping_fee: float
    other_charges: Optional[Dict[str, Any]] = None
    notes: Optional[str] = None
    terms_and_conditions: Optional[str] = None
    reference_number: Optional[str] = None
    po_number: Optional[str] = None
    cancellaton_reason: Optional[str] = None
    was_updated: bool
    was_sent: Optional[datetime] = None
    paid_at: Optional[datetime] = None
    marked_unpaid_at: Optional[datetime] = None
    pdf_path: Optional[str] = None
    attachments: Optional[List[str]] = None
    send_reminder: bool
    reminder_days: List[int]
    is_active: bool
    created_at: datetime
    updated_at: Optional[datetime] = None
    created_by_id: Optional[int] = None

    class Config:
        from_attributes = True