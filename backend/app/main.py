"""Main application entry point."""
import time
from contextlib import asynccontextmanager
from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
from fastapi.middleware.cors import CORSMiddleware

from app.config import get_settings
from app.database import engine, Base
from app.api.v1 import auth, leads, customers, services, technicians, invoices, quotes, inventory, reports, dispatch

settings = get_settings()

# Import models to ensure they're registered
from app.models import user, lead, customer, service, technician, invoice

app = FastAPI(
    title="Well Wisher 365 CRM API",
    description="Customer Relationship Management API for service businesses",
    version="1.0.0",
    docs_url="/docs",
    redoc_url="/redoc",
    openapi_url="/openapi.json",
)


@asynccontextmanager
async def lifespan(app_instance: FastAPI):
    """Application lifespan events."""
    # Startup
    print("Starting Well Wisher 365 CRM API...")
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
    yield
    # Shutdown
    print("Shutting down Well Wisher 365 CRM API...")


@app.exception_handler(Exception)
async def global_exception_handler(request: Request, exc: Exception):
    """Global exception handler."""
    print(f"Exception occurred: {exc}")
    return JSONResponse(
        status_code=500,
        content={"detail": "Internal server error", "error": str(exc)},
    )


# Middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.BACKEND_CORS_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# Include routers
app.include_router(auth.router, prefix="/api/v1/auth", tags=["Authentication"])
app.include_router(leads.router, prefix="/api/v1/leads", tags=["Leads"])
app.include_router(customers.router, prefix="/api/v1/customers", tags=["Customers"])
app.include_router(services.router, prefix="/api/v1/services", tags=["Services"])
app.include_router(technicians.router, prefix="/api/v1/technicians", tags=["Technicians"])
app.include_router(invoices.router, prefix="/api/v1/invoices", tags=["Invoices"])
app.include_router(quotes.router, prefix="/api/v1/quotes", tags=["Quotes"])
app.include_router(inventory.router, prefix="/api/v1/inventory", tags=["Inventory"])
app.include_router(reports.router, prefix="/api/v1/reports", tags=["Reports"])
app.include_router(dispatch.router, prefix="/api/v1/dispatch", tags=["Dispatch"])


# Health check endpoint
@app.get("/health", tags=["Health"])
async def health_check():
    """Health check endpoint."""
    return {"status": "healthy", "timestamp": time.time()}


# Root endpoint
@app.get("/", tags=["Root"])
async def root():
    """Root endpoint."""
    return {
        "message": "Welcome to Well Wisher 365 CRM API",
        "version": "1.0.0",
        "docs": "/docs",
        "redoc": "/redoc",
    }