"""Database models package."""
from app.models.user import User, UserRole, UserStatus
from app.models.lead import Lead, LeadStatus, LeadSource, LeadPriority
from app.models.customer import Customer, CustomerStatus
from app.models.service import (
    Service, ServiceStatus, ServiceType, Priority,
    ServiceItem, TechnicianAssignment
)
from app.models.technician import Technician, TechnicianStatus
from app.models.invoice import Invoice, InvoiceStatus, InvoiceItem
from app.models.inventory import InventoryItem, Category, Unit
from app.models.contract import Contract, ContractStatus

__all__ = [
    # User models
    "User",
    "UserRole",
    "UserStatus",
    # Lead models
    "Lead",
    "LeadStatus",
    "LeadSource",
    "LeadPriority",
    # Customer models
    "Customer",
    "CustomerStatus",
    # Service models
    "Service",
    "ServiceStatus",
    "ServiceType",
    "Priority",
    "ServiceItem",
    "TechnicianAssignment",
    # Technician models
    "Technician",
    "TechnicianStatus",
    # Invoice models
    "Invoice",
    "InvoiceStatus",
    "InvoiceItem",
    # Inventory models
    "InventoryItem",
    "Category",
    "Unit",
    # Contract models
    "Contract",
    "ContractStatus",
]