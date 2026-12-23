"""Pydantic schemas package."""
from app.schemas.auth import Token, TokenPayload, UserCreate, UserUpdate, UserResponse, RefreshToken
from app.schemas.lead import LeadCreate, LeadUpdate, LeadResponse, LeadStatusUpdate
from app.schemas.customer import (
    CustomerCreate, CustomerUpdate, CustomerResponse,
    ContactCreate, ContactUpdate, ContactResponse
)
from app.schemas.service import (
    ServiceCreate, ServiceUpdate, ServiceResponse,
    ServiceItemCreate, ServiceItemUpdate, ServiceItemResponse
)
from app.schemas.technician import TechnicianCreate, TechnicianUpdate, TechnicianResponse
from app.schemas.invoice import InvoiceCreate, InvoiceUpdate, InvoiceResponse, PaymentCreate
from app.schemas.common import (
    Message,
    ErrorResponse,
    PaginationParams,
    PaginatedResponse,
    FilterParams,
    SortParams,
)

__all__ = [
    # Auth schemas
    "Token",
    "TokenPayload",
    "UserCreate",
    "UserUpdate",
    "UserResponse",
    "RefreshToken",
    # Lead schemas
    "LeadCreate",
    "LeadUpdate",
    "LeadResponse",
    "LeadStatusUpdate",
    # Customer schemas
    "CustomerCreate",
    "CustomerUpdate",
    "CustomerResponse",
    "ContactCreate",
    "ContactUpdate",
    "ContactResponse",
    # Service schemas
    "ServiceCreate",
    "ServiceUpdate",
    "ServiceResponse",
    "ServiceItemCreate",
    "ServiceItemUpdate",
    "ServiceItemResponse",
    # Technician schemas
    "TechnicianCreate",
    "TechnicianUpdate",
    "TechnicianResponse",
    # Invoice schemas
    "InvoiceCreate",
    "InvoiceUpdate",
    "InvoiceResponse",
    "PaymentCreate",
    # Common schemas
    "Message",
    "ErrorResponse",
    "PaginationParams",
    "PaginatedResponse",
    "FilterParams",
    "SortParams",
]