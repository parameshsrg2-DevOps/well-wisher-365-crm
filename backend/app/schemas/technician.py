"""Technician schemas."""
from datetime import datetime
from typing import Optional, List, Any, Dict

from pydantic import BaseModel, Field


class TechnicianBase(BaseModel):
    """Base technician schema."""
    first_name: str = Field(..., max_length=100)
    last_name: str = Field(..., max_length=100)
    email: Optional[str] = Field(None, max_length=255)
    phone: Optional[str] = Field(None, max_length=20)
    employee_id: Optional[str] = Field(None, max_length=50)
    profile_photo_url: Optional[str] = Field(None, max_length=500)
    bio: Optional[str] = Field(None)
    experience_years: int = Field(default=0, ge=0)
    skills: Optional[List[str]] = Field(None)
    certifications: Optional[List[Dict[str, Any]]] = None
    license_number: Optional[str] = Field(None, max_length=100)
    has_vehicle: bool = False
    vehicle_plate: Optional[str] = Field(None, max_length=20)
    vehicle_make: Optional[str] = Field(None, max_length=100)
    vehicle_model: Optional[str] = Field(None, max_length=100)
    vehicle_year: Optional[int] = Field(None, ge=1886)
    work_start_time: str = Field(default="08:00", max_length=10)
    work_end_time: str = Field(default="17:00", max_length=10)
    working_days: Optional[Dict[str, bool]] = None


class TechnicianCreate(TechnicianBase):
    """Schema for creating a technician."""
    pass


class TechnicianUpdate(BaseModel):
    """Schema for updating a technician."""
    first_name: Optional[str] = Field(None, max_length=100)
    last_name: Optional[str] = Field(None, max_length=100)
    email: Optional[str] = Field(None, max_length=255)
    phone: Optional[str] = Field(None, max_length=20)
    employee_id: Optional[str] = Field(None, max_length=50)
    profile_photo_url: Optional[str] = Field(None, max_length=500)
    bio: Optional[str] = Field(None)
    experience_years: Optional[int] = Field(None, ge=0)
    skills: Optional[List[str]] = Field(None)
    certifications: Optional[List[Dict[str, Any]]] = None
    license_number: Optional[str] = Field(None, max_length=100)
    has_vehicle: Optional[bool] = None
    vehicle_plate: Optional[str] = Field(None, max_length=20)
    vehicle_make: Optional[str] = Field(None, max_length=100)
    vehicle_model: Optional[str] = Field(None, max_length=100)
    vehicle_year: Optional[int] = Field(None, ge=1886)
    status: Optional[str] = Field(None, pattern='^(active|inactive|on_leave|suspended)$')
    is_available: Optional[bool] = None
    is_on_duty: Optional[bool] = None
    work_start_time: Optional[str] = Field(None, max_length=10)
    work_end_time: Optional[str] = Field(None, max_length=10)
    working_days: Optional[Dict[str, bool]] = None


class TechnicianScheduleBase(BaseModel):
    """Base technician schedule schema."""
    date: datetime
    start_time: datetime
    end_time: datetime
    is_booked: bool = False
    service_id: Optional[int] = None


class TechnicianScheduleCreate(TechnicianScheduleBase):
    """Schema for creating a technician schedule."""
    technician_id: int


class TechnicianScheduleResponse(BaseModel):
    """Schema for technician schedule response."""
    id: int
    technician_id: int
    date: datetime
    start_time: datetime
    end_time: datetime
    is_booked: bool
    service_id: Optional[int] = None
    created_at: datetime
    updated_at: Optional[datetime] = None

    class Config:
        from_attributes = True


class TechnicianResponse(BaseModel):
    """Schema for technician response."""
    id: int
    first_name: str
    last_name: str
    email: Optional[str] = None
    phone: Optional[str] = None
    employee_id: Optional[str] = None
    profile_photo_url: Optional[str] = None
    bio: Optional[str] = None
    experience_years: int
    skills: Optional[List[str]] = None
    certifications: Optional[List[Dict[str, Any]]] = None
    license_number: Optional[str] = None
    has_vehicle: bool
    vehicle_plate: Optional[str] = None
    vehicle_make: Optional[str] = None
    vehicle_model: Optional[str] = None
    vehicle_year: Optional[int] = None
    status: str
    is_available: bool
    is_on_duty: bool
    work_start_time: str
    work_end_time: str
    working_days: Optional[Dict[str, bool]] = None
    total_jobs_completed: int
    total_jobs_declined: int
    average_rating: float
    total_earnings: float
    overtime_hours: float
    hire_date: datetime
    is_active: bool
    created_at: datetime
    updated_at: Optional[datetime] = None
    user_id: Optional[int] = None

    class Config:
        from_attributes = True