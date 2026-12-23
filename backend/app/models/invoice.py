"""Invoice model."""
from datetime import datetime
from enum import Enum
from typing import Optional, List

from sqlalchemy import Column, Integer, String, DateTime, Enum as SAEnum, ForeignKey, Text, Float, Boolean, JSON
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func

from app.models.base import BaseModel


class InvoiceStatus(str, Enum):
    """Invoice status enumeration."""
    DRAFT = "draft"
    SENT = "sent"
    PARTIALLY_PAID = "partially_paid"
    PAID = "paid"
    OVERDUE = "overdue"
    CANCELLED = "cancelled"
    VOID = "void"


class PaymentMethod(str, Enum):
    """Payment method enumeration."""
    CASH = "cash"
    CARD = "card"
    BANK_TRANSFER = "bank_transfer"
    PIX = "pix"
    CHECK = "check"
    CHEQUE = "cheque"
    APP_PAYMENT = "app_payment"
    OTHER = "other"


class Payment(BaseModel):
    """Payment model for invoice payments."""

    invoice_id = Column(Integer, ForeignKey("invoice.id"), nullable=False)
    invoice = relationship("Invoice", foreign_keys=[invoice_id], back_populates="payments")

    amount = Column(Float, nullable=False)
    method = Column(SAEnum(PaymentMethod), nullable=False)
    reference = Column(String(255), nullable=True)  # transaction ID, check number, etc.
    notes = Column(Text, nullable=True)
    received_by_id = Column(Integer, ForeignKey("user.id"), nullable=True)
    received_by = relationship("User", foreign_keys=[received_by_id])


class Invoice(BaseModel):
    """Invoice model for billing."""

    # Invoice number
    number = Column(String(50), unique=True, nullable=False, index=True)
    prefix = Column(String(10), default="INV")
    suffix = Column(String(10), nullable=True)

    # Invoice type
    type = Column(String(50), default="invoice")  # invoice, quote, proforma

    # Customer relationship
    customer_id = Column(Integer, ForeignKey("customer.id"), nullable=False)
    customer = relationship("Customer", foreign_keys=[customer_id], back_populates="invoices")

    # Service relationship
    service_id = Column(Integer, ForeignKey("service.id"), nullable=True)
    service = relationship("Service", foreign_keys=[service_id])

    # Created by
    created_by_id = Column(Integer, ForeignKey("user.id"), nullable=True)
    created_by = relationship("User", foreign_keys=[created_by_id], viewonly=True)
    updated_by_id = Column(Integer, ForeignKey("user.id"), nullable=True)
    updated_by = relationship("User", foreign_keys=[updated_by_id], viewonly=True)

    # Invoice details
    status = Column(SAEnum(InvoiceStatus), default=InvoiceStatus.DRAFT, nullable=False)
    issue_date = Column(DateTime(timezone=True), nullable=True)
    due_date = Column(DateTime(timezone=True), nullable=True)
    payment_terms = Column(String(100), default="Net 30")

    # Line items
    items = Column(JSON, nullable=True)  # [{description, quantity, unit_price, tax_rate, total}]
    total_quantity = Column(Float, default=0.0)

    # Financial summary
    subtotal = Column(Float, default=0.0)
    tax_amount = Column(Float, default=0.0)
    discount_amount = Column(Float, default=0.0)
    total_amount = Column(Float, default=0.0)
    amount_paid = Column(Float, default=0.0)
    amount_due = Column(Float, default=0.0)

    # Tax configuration
    tax_rate = Column(Float, default=0.0)
    tax_type = Column(String(50), nullable=True)  # percentage, fixed, vat, gst, etc.
    tax_included = Column(Boolean, default=False)

    # Currency
    currency = Column(String(3), default="USD")
    exchange_rate = Column(Float, default=1.0)

    # Additional charges
    shipping_fee = Column(Float, default=0.0)
    other_charges = Column(JSON, nullable=True)

    # Notes and history
    notes = Column(Text, nullable=True)
    terms_and_conditions = Column(Text, nullable=True)
    cancellation_reason = Column(Text, nullable=True)

    # Metadata
    reference_number = Column(String(100), nullable=True)
    po_number = Column(String(100), nullable=True)

    # Status tracking
    was_updated = Column(Boolean, default=False)
    was_sent = Column(DateTime(timezone=True), nullable=True)
    paid_at = Column(DateTime(timezone=True), nullable=True)
    marked_unpaid_at = Column(DateTime(timezone=True), nullable=True)

    # PDF and attachments
    pdf_path = Column(String(500), nullable=True)
    attachments = Column(JSON, nullable=True)

    # Reminder settings
    send_reminder = Column(Boolean, default=True)
    reminder_days = Column(JSON, default=[7, 14, 21])  # Store as JSON array for SQLite compatibility

    # Relationships
    payments = relationship("Payment", back_populates="invoice", cascade="all, delete-orphan")
    invoice_items = relationship("InvoiceItem", back_populates="invoice", cascade="all, delete-orphan")


class InvoiceItem(BaseModel):
    """Invoice line item model."""

    invoice_id = Column(Integer, ForeignKey("invoice.id"), nullable=False)
    invoice = relationship("Invoice", foreign_keys=[invoice_id], back_populates="invoice_items")

    description = Column(String(500), nullable=False)
    quantity = Column(Float, default=1.0)
    unit_price = Column(Float, default=0.0)
    tax_rate = Column(Float, default=0.0)
    tax_amount = Column(Float, default=0.0)
    discount_rate = Column(Float, default=0.0)
    discount_amount = Column(Float, default=0.0)
    total = Column(Float, default=0.0)
    service_item_id = Column(Integer, nullable=True)
    sort_order = Column(Integer, default=0)