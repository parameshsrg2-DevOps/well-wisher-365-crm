"""Technician model."""
from datetime import datetime
from enum import Enum
from typing import Optional, List

from sqlalchemy import Column, Integer, String, DateTime, Enum as SAEnum, ForeignKey, Text, Float, Boolean, JSON
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func

from app.models.base import BaseModel


class TechnicianStatus(str, Enum):
    """Technician status enumeration."""
    ACTIVE = "active"
    INACTIVE = "inactive"
    ON_LEAVE = "on_leave"
    SUSPENDED = "suspended"


class TechnicianSkill(str, Enum):
    """Technician skill enumeration."""
    PLUMBING = "plumbing"
    ELECTRICAL = "electrical"
    HVAC = "hvac"
    CARPENTRY = "carpentry"
    PAINTING = "painting"
    GENERAL = "general"
    WARRANTY = "warranty"
    INSTALLATION = "installation"
    MAINTENANCE = "maintenance"


class Technician(BaseModel):
    """Technician model for field staff."""

    # Basic info
    first_name = Column(String(100), nullable=False)
    last_name = Column(String(100), nullable=False)
    email = Column(String(255), nullable=True, unique=True)
    phone = Column(String(20), nullable=True)
    employee_id = Column(String(50), unique=True, nullable=True)

    # Profile
    profile_photo_url = Column(String(500), nullable=True)
    bio = Column(Text, nullable=True)
    experience_years = Column(Integer, default=0)

    # Skills and certifications
    skills = Column(JSON, nullable=True)  # Store as JSON array for SQLite compatibility
    certifications = Column(JSON, nullable=True)  # [{name, expiry, issuing_org}]
    license_number = Column(String(100), nullable=True)

    # Vehicle
    has_vehicle = Column(Boolean, default=False)
    vehicle_plate = Column(String(20), nullable=True)
    vehicle_make = Column(String(100), nullable=True)
    vehicle_model = Column(String(100), nullable=True)
    vehicle_year = Column(Integer, nullable=True)

    # Status
    status = Column(SAEnum(TechnicianStatus), default=TechnicianStatus.ACTIVE, nullable=False)
    is_available = Column(Boolean, default=True)
    is_on_duty = Column(Boolean, default=False)

    # Availability
    work_start_time = Column(String(10), default="08:00")  # HH:MM
    work_end_time = Column(String(10), default="17:00")
    working_days = Column(JSON, default={"mon": True, "tue": True, "wed": True, "thu": True, "fri": True})

    # Performance metrics
    total_jobs_completed = Column(Integer, default=0)
    total_jobs_declined = Column(Integer, default=0)
    average_rating = Column(Float, default=0.0)
    total_earnings = Column(Float, default=0.0)
    overtime_hours = Column(Float, default=0.0)

    # Schedule
    current_location = Column(JSON, nullable=True)  # {lat, lng, address, updated_at}
    last_known_location = Column(JSON, nullable=True)

    # Assignment
    assigned_to_id = Column(Integer, ForeignKey("user.id"), nullable=True)
    assigned_to = relationship("User", foreign_keys=[assigned_to_id])
    user_id = Column(Integer, ForeignKey("user.id"), nullable=True)
    user = relationship("User", foreign_keys=[user_id])

    # Calendar
    calendar = Column(JSON, nullable=True)  # {date: {start, end, booked}}

    # Preferences
    notification_preference = Column(JSON, nullable=True)  # {email, sms, whatsapp}
    equipment = Column(JSON, nullable=True)  # [{name, serial, notes}]


class TechnicianSchedule(BaseModel):
    """Technician schedule model."""

    technician_id = Column(Integer, ForeignKey("technician.id"), nullable=False)
    technician = relationship("Technician", foreign_keys=[technician_id])

    date = Column(DateTime(timezone=True), nullable=False)
    start_time = Column(DateTime(timezone=True), nullable=False)
    end_time = Column(DateTime(timezone=True), nullable=False)
    is_booked = Column(Boolean, default=False)
    service_id = Column(Integer, ForeignKey("service.id"), nullable=True)
    service = relationship("Service", foreign_keys=[service_id])

    # Route optimization
    route_index = Column(Integer, nullable=True)
    distance_from_previous = Column(Float, nullable=True)
    estimated_travel_time = Column(Integer, nullable=True)  # minutes