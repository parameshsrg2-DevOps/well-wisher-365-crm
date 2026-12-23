"""Dispatch schemas."""
from datetime import datetime
from typing import Optional, List

from pydantic import BaseModel, Field


class DispatchAssignment(BaseModel):
    """Schema for dispatch assignment."""
    service_id: int
    technician_ids: List[int] = Field(..., min_length=1)
    start_time: Optional[datetime] = None
    end_time: Optional[datetime] = None
    notes: Optional[str] = None


class DispatchSuggestion(BaseModel):
    """Schema for dispatch suggestion."""
    technician_id: int
    first_name: str
    last_name: str
    skills: Optional[List[str]] = None
    is_available: bool
    assigned_count: int


class RouteOptimization(BaseModel):
    """Schema for route optimization request."""
    technician_id: int
    service_ids: List[int] = Field(..., min_length=1)
    start_location: Optional[dict] = None  # {lat, lng, address}


class RouteOptimizationResponse(BaseModel):
    """Schema for route optimization response."""
    optimized_order: List[int]
    total_distance: float  # km
    estimated_time: int  # minutes
    route_points: List[dict]  # [{lat, lng, service_id, address}]