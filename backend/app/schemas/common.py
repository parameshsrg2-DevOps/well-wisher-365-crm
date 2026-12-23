"""Common Pydantic schemas."""
from datetime import datetime
from typing import Optional, List, Generic, TypeVar, Any

from pydantic import BaseModel, Field, field_validator

T = TypeVar("T")


class Message(BaseModel):
    """Generic message response."""

    message: str = Field(..., description="Response message")
    detail: Optional[str] = Field(None, description="Additional details")


class ErrorResponse(BaseModel):
    """Error response model."""

    error: str = Field(..., description="Error type")
    detail: Optional[str] = Field(None, description="Error details")
    code: Optional[int] = Field(None, description="Error code")


class PaginationParams(BaseModel):
    """Pagination parameters."""

    page: int = Field(default=1, ge=1, description="Page number")
    page_size: int = Field(default=20, ge=1, le=100, description="Items per page")

    @property
    def offset(self) -> int:
        """Calculate offset for pagination."""
        return (self.page - 1) * self.page_size


class PaginatedResponse(BaseModel, Generic[T]):
    """Paginated response model."""

    items: List[T] = Field(..., description="List of items")
    total: int = Field(..., description="Total number of items")
    page: int = Field(..., description="Current page number")
    page_size: int = Field(..., description="Items per page")
    total_pages: int = Field(..., description="Total number of pages")

    class Config:
        from_attributes = True


class FilterParams(BaseModel):
    """Filter parameters for queries."""

    search: Optional[str] = Field(None, description="Search term")
    is_active: Optional[bool] = Field(None, description="Filter by active status")
    created_after: Optional[datetime] = Field(None, description="Filter by creation date")
    created_before: Optional[datetime] = Field(None, description="Filter by creation date")
    updated_after: Optional[datetime] = Field(None, description="Filter by update date")
    updated_before: Optional[datetime] = Field(None, description="Filter by update date")

    class Config:
        from_attributes = True


class SortParams(BaseModel):
    """Sorting parameters for queries."""

    sort_by: Optional[str] = Field(None, description="Field to sort by")
    sort_order: str = Field(default="asc", description="Sort order: asc or desc")

    class Config:
        from_attributes = True


class AuditInfo(BaseModel):
    """Audit information mixin."""

    id: int
    created_at: Optional[datetime] = None
    updated_at: Optional[datetime] = None
    created_by: Optional[int] = None
    updated_by: Optional[int] = None
    is_active: bool = True

    class Config:
        from_attributes = True


class Address(BaseModel):
    """Address model."""

    street: Optional[str] = None
    street2: Optional[str] = None
    city: Optional[str] = None
    state: Optional[str] = None
    postal_code: Optional[str] = None
    country: Optional[str] = None
    latitude: Optional[float] = None
    longitude: Optional[float] = None

    class Config:
        from_attributes = True


class Location(BaseModel):
    """Location model with GPS coordinates."""

    address: Optional[str] = None
    city: Optional[str] = None
    state: Optional[str] = None
    postal_code: Optional[str] = None
    country: Optional[str] = None
    latitude: Optional[float] = None
    longitude: Optional[float] = None
    formatted_address: Optional[str] = None

    class Config:
        from_attributes = True