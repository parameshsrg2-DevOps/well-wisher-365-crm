# Well Wisher 365 CRM Application

## Overview
A complete CRM system transformation of the existing Well Wisher 365 pest control website, preserving the original design while adding comprehensive CRM features.

## Project Structure

```
well-wisher-365-crm/
├── backend/                    # FastAPI Backend
│   ├── app/
│   │   ├── __init__.py
│   │   ├── main.py
│   │   ├── config.py
│   │   ├── database.py
│   │   ├── models/           # SQLAlchemy models
│   │   ├── schemas/          # Pydantic schemas
│   │   ├── api/              # REST endpoints
│   │   └── services/         # Business logic
│   ├── alembic/              # Database migrations
│   ├── requirements.txt
│   ├── Dockerfile
│   └── docker-compose.yml
├── frontend/                   # Vue 3 + Vite Frontend
│   ├── src/
│   │   ├── main.ts
│   │   ├── App.vue
│   │   ├── router/
│   │   ├── stores/           # Pinia stores
│   │   ├── services/         # API client
│   │   ├── types/            # TypeScript interfaces
│   │   ├── utils/            # Constants & helpers
│   │   ├── components/
│   │   │   ├── layout/       # Header, Sidebar, Footer
│   │   │   ├── cards/        # StatsCard, Card
│   │   │   └── charts/       # RevenueChart, PieChart
│   │   └── views/            # Dashboard, Leads, Customers, etc.
│   ├── package.json
│   ├── vite.config.ts
│   └── index.html
├── shared/                     # Shared types and constants
│   ├── types/
│   └── constants/
    ├── services.ts
    ├── sectors.ts
    ├── localities.ts
    └── pricing.ts
```

## Key Features (Phase 1 Implementation)

### Dashboard
- Statistics cards with live data (Leads, Revenue, Customers, Technicians)
- Lead pipeline visualization (Kanban-style stage distribution)
- Top technicians performance board
- Recent completed services list
- Revenue trend chart
- Leads by source pie chart

### Lead Management
- Leads list view with filtering by status/source
- Lead detail view with full customer information
- Drag-drop stage transition (New → Contacted → Qualified → Quoted → Won/Lost)
- Bulk assign leads to technicians
- Convert leads to customers
- Notes & activity tracking

### Customer Management
- Customer 360° profile view
- Service history timeline
- Contract management
- Payment history
- Communication log
- Address management with Hyderabad localities

### Service Scheduling
- FullCalendar integration for job scheduling
- Dispatch board with drag-drop assignment
- Technician availability & GPS tracking
- Job checklist completion
- Material usage logging
- Before/after photo capture

### Quote & Invoice Builder
- BHK-based dynamic pricing (1-5 BHK)
- Sector-specific pricing modules
- GST-compliant invoice generation
- PDF generation via WeasyPrint
- Razorpay payment integration
- WhatsApp invoice delivery

### Technician Mobile (PWA)
- Offline-first design
- GPS check-in/check-out
- Camera integration for photo evidence
- Push notifications for new jobs
- Material barcode scanning
- Customer signature capture

## Technology Stack

### Backend (FastAPI)
- Python 3.11
- FastAPI with async support
- SQLAlchemy 2.0 with asyncpg
- PostgreSQL database
- Redis for caching & Celery background tasks
- JWT authentication with RBAC
- OpenAPI/Swagger documentation
- WhatsApp Business API integration
- Razorpay payment gateway

### Frontend (Vue 3)
- Vue 3 + TypeScript + Vite
- Pinia state management
- Vue Router for navigation
- Tailwind CSS with custom design tokens
- Hero Icons for UI
- Chart.js + vue-chartjs for analytics
- FullCalendar for scheduling
- Axios for API calls
- Vue3-tippy for tooltips
- html2pdf for document generation

### DevOps
- Docker Compose (PostgreSQL + Redis + API + Frontend)
- GitHub Actions CI/CD
- Health checks & monitoring
- SSL/TLS termination

## Getting Started

### Prerequisites
- Docker & Docker Compose
- Node.js 20+ (for frontend development)
- Python 3.11+ (for backend development)
- PostgreSQL (if running without Docker)

### Backend Setup
```bash
cd backend
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
cp .env.example .env  # Configure database, JWT, WhatsApp keys
alembic upgrade head
uvicorn app.main:app --host 0.0.0.0 --port 8000
```

### Frontend Setup
```bash
cd frontend
npm install
cp .env.example .env  # Set VITE_API_URL
npm run dev
```

### Docker (Full Stack)
```bash
cd well-wisher-365-crm
docker-compose up -d
# Access:
# Frontend: http://localhost:3000
# API: http://localhost:8000
# Docs: http://localhost:8000/docs
```

## Demo Credentials (Default)
- **Admin**: admin@wellwisher365.com / admin123
- **Manager**: manager@wellwisher365.com / manager123
- **Technician**: tech@wellwisher365.com / tech123

## API Documentation
Once running, access the interactive Swagger documentation at:
```
http://localhost:8000/docs
```

## Key Integration Points with Original Website

### Form Submissions (Preserving Existing UX)
- **Contact Forms** (index.html, contact.html) → `/api/leads` endpoint
- **Pest Buddy Widget** (sectors.html:721-750) → Lead with full conversation context, source: 'pest-buddy'
- **Pricing Calculator** (pricing.html:1053-1133) → Lead with service, BHK, calculated price, source: 'pricing-calculator'
- **Floating Contact Widget** (sectors.html:1276-1533) → Lead with source tracking (WhatsApp/Call)

### Design Preservation
- Primary color: `#002F47` (primary-blue)
- Accent green: `#299B40` 
- Accent red: `#E00025`
- WhatsApp green: `#168D49`
- Bootstrap 5.x layout preserved
- GSAP/ScrollTrigger animations retained
- Swiper.js sliders maintained
- All 80+ Hyderabad locality links from footer

## Roadmap (Phases 2-5)

Phase 2 (Weeks 5-8): Full API, database, WhatsApp integration  
Phase 3 (Weeks 9-12): Marketing automation, AI lead scoring  
Phase 4 (Weeks 13-14): Testing, deployment, go-live  
Phase 5 (Months 4-6): Native mobile apps for technicians & customers

## License
Proprietary - Well Wisher 365 Pest Control Services