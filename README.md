# MXS Technologies — K2 / KSquare Consultancy Portal

Dynamic consultancy website and customer portal for **mxs-technologies.com**.

The project includes a public business website, customer account portal, engineering file uploads, requirement tracking, work notes, invoices, payments, and an admin dashboard.

## Stack

```text
Backend   : Python, FastAPI, SQLAlchemy
Frontend  : TypeScript, Vite, HTML/CSS
Database  : SQLite
Deploy    : Docker, Docker Compose, Nginx
Cloud     : GCP Compute Engine / Cloud Run demo config
```

## Major Features

```text
Public website pages
Customer accounts
Requirement notes and updates
Engineering file uploads
CAD / Gerber / Schematic / Siteplan / DOCX / PDF / PPT / Image support
Work done notes and deliverables
Invoices / bills
Payment history
Total billed / total paid / pending payment dashboard
Admin dashboard with work domain, contacts, invoices, payments, and files
```

## Pages

```text
Home
About Kartik
Services
Industries
Projects
Process
Payments
Contact
Customer Portal
Admin Dashboard
```

## Quick Start — Docker Compose

```bash
cp .env.example .env
docker compose up -d --build
```

Open:

```text
Website: http://localhost/
API:     http://localhost/api/docs
Backend direct: http://localhost:8000/docs
```

## Quick Start — Local Development

### Backend

```bash
cd backend
python -m venv .venv
source .venv/bin/activate   # Linux/macOS
# .venv\Scripts\activate    # Windows
pip install -r requirements.txt
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

### Frontend

```bash
cd frontend
npm install
npm run dev
```

Open:

```text
http://localhost:5173
```

## Environment

Copy `.env.example` to `.env` before running Docker Compose.

```env
APP_ENV=production
DATA_DIR=/app/data
UPLOAD_DIR=/app/uploads
DATABASE_URL=sqlite:////app/data/mxs_technologies.db
CORS_ORIGINS=*
```

## File Upload Categories

```text
CAD File
Gerber File
Schematic
PCB Design
Site Plan
Drawing
BOM
Report
Image Reference
Archive
Requirement
Work Done
Invoice
Payment Proof
Presentation
Manufacturing Notes
Inspection Data
```

## Deployment Guides

```text
docs/deployment/ubuntu-esxi-docker.md
docs/deployment/gcp-compute-engine.md
docs/deployment/gcp-cloud-run.md
docs/deployment/github-setup.md
```

## Recommended Production Path

For **HP Local ESXi Ubuntu Server** or **GCP Compute Engine VM**, use:

```bash
docker compose up -d --build
```

SQLite is suitable for a small consultancy portal on a VM because the database and uploads can live on persistent disk volumes.

For **GCP Cloud Run**, this repo includes a single-container demo deployment. For production Cloud Run, migrate SQLite to Cloud SQL and file uploads to Cloud Storage.

## Security Notes Before Public Launch

Add these before exposing admin/customer portal publicly:

```text
Admin login and customer login
Password hashing and session/JWT authentication
Role-based access control
Upload size limits
Virus/malware scanning for uploaded files
Private file download authorization
HTTPS
Backups
Audit logs
```
