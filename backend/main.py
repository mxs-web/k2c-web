from fastapi import FastAPI, Depends, UploadFile, File, Form, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse
from sqlalchemy.orm import Session
from sqlalchemy import func
from pathlib import Path
from datetime import datetime
import os
import shutil, uuid

from database import Base, engine, get_db
from models import Customer, Enquiry, Requirement, ProjectFile, Invoice, Payment
from schemas import CustomerCreate, CustomerOut, EnquiryCreate, EnquiryOut, RequirementCreate, RequirementUpdate, RequirementOut, InvoiceCreate, InvoiceOut, PaymentCreate, PaymentOut, ProjectFileOut
from file_config import UPLOAD_CATEGORIES, ALLOWED_EXTENSIONS, ALL_EXTENSIONS

Base.metadata.create_all(bind=engine)

app = FastAPI(title="MXS Technologies / K2 Consultancy Portal", version="4.0.0")
app.add_middleware(
    CORSMiddleware,
    allow_origins=[origin.strip() for origin in os.getenv("CORS_ORIGINS", "*").split(",")],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

UPLOAD_DIR = Path(os.getenv("UPLOAD_DIR", Path(__file__).resolve().parent / "uploads"))
UPLOAD_DIR.mkdir(exist_ok=True)

@app.get("/")
def health():
    return {"status": "ok", "message": "MXS Technologies K2 Consultancy API", "version": "4.0.0"}

@app.get("/api/file-config")
def file_config():
    return {"categories": UPLOAD_CATEGORIES, "allowed_extensions": ALLOWED_EXTENSIONS, "all_extensions": ALL_EXTENSIONS}

@app.post("/api/enquiries", response_model=EnquiryOut)
def create_enquiry(payload: EnquiryCreate, db: Session = Depends(get_db)):
    enquiry = Enquiry(**payload.model_dump())
    db.add(enquiry); db.commit(); db.refresh(enquiry)
    return enquiry

@app.get("/api/enquiries", response_model=list[EnquiryOut])
def list_enquiries(db: Session = Depends(get_db)):
    return db.query(Enquiry).order_by(Enquiry.created_at.desc()).all()

@app.patch("/api/enquiries/{enquiry_id}/status")
def update_enquiry_status(enquiry_id: int, status: str, db: Session = Depends(get_db)):
    item = db.get(Enquiry, enquiry_id)
    if not item: raise HTTPException(404, "Enquiry not found")
    item.status = status
    db.commit()
    return {"ok": True, "status": item.status}

@app.post("/api/customers", response_model=CustomerOut)
def create_customer(payload: CustomerCreate, db: Session = Depends(get_db)):
    customer = Customer(**payload.model_dump())
    db.add(customer); db.commit(); db.refresh(customer)
    return customer

@app.get("/api/customers", response_model=list[CustomerOut])
def list_customers(db: Session = Depends(get_db)):
    return db.query(Customer).order_by(Customer.created_at.desc()).all()

@app.get("/api/customers/{customer_id}", response_model=CustomerOut)
def get_customer(customer_id: int, db: Session = Depends(get_db)):
    item = db.get(Customer, customer_id)
    if not item: raise HTTPException(404, "Customer not found")
    return item

@app.post("/api/requirements", response_model=RequirementOut)
def create_requirement(payload: RequirementCreate, db: Session = Depends(get_db)):
    if not db.get(Customer, payload.customer_id): raise HTTPException(404, "Customer not found")
    req = Requirement(**payload.model_dump())
    db.add(req); db.commit(); db.refresh(req)
    return req

@app.get("/api/requirements", response_model=list[RequirementOut])
def list_requirements(customer_id: int | None = None, db: Session = Depends(get_db)):
    q = db.query(Requirement)
    if customer_id: q = q.filter(Requirement.customer_id == customer_id)
    return q.order_by(Requirement.updated_at.desc()).all()

@app.patch("/api/requirements/{requirement_id}", response_model=RequirementOut)
def update_requirement(requirement_id: int, payload: RequirementUpdate, db: Session = Depends(get_db)):
    req = db.get(Requirement, requirement_id)
    if not req: raise HTTPException(404, "Requirement not found")
    for k, v in payload.model_dump(exclude_unset=True).items():
        setattr(req, k, v)
    req.updated_at = datetime.utcnow()
    db.commit(); db.refresh(req)
    return req

@app.post("/api/files", response_model=ProjectFileOut)
def upload_file(
    customer_id: int = Form(...),
    category: str = Form(...),
    notes: str | None = Form(None),
    file: UploadFile = File(...),
    db: Session = Depends(get_db)
):
    if not db.get(Customer, customer_id): raise HTTPException(404, "Customer not found")
    ext = Path(file.filename).suffix.lower()
    if ext not in ALL_EXTENSIONS:
        raise HTTPException(400, f"Unsupported file type: {ext}. Use /api/file-config for allowed types.")
    if category not in UPLOAD_CATEGORIES:
        raise HTTPException(400, f"Unsupported category: {category}")
    safe_name = f"{datetime.utcnow().strftime('%Y%m%d%H%M%S')}_{uuid.uuid4().hex}{ext}"
    target = UPLOAD_DIR / safe_name
    with target.open("wb") as buffer:
        shutil.copyfileobj(file.file, buffer)
    record = ProjectFile(
        customer_id=customer_id, category=category, original_filename=file.filename,
        stored_filename=safe_name, content_type=file.content_type, size_bytes=target.stat().st_size, notes=notes
    )
    db.add(record); db.commit(); db.refresh(record)
    return record

@app.get("/api/files", response_model=list[ProjectFileOut])
def list_files(customer_id: int | None = None, category: str | None = None, db: Session = Depends(get_db)):
    q = db.query(ProjectFile)
    if customer_id: q = q.filter(ProjectFile.customer_id == customer_id)
    if category: q = q.filter(ProjectFile.category == category)
    return q.order_by(ProjectFile.created_at.desc()).all()

@app.get("/api/files/{file_id}/download")
def download_file(file_id: int, db: Session = Depends(get_db)):
    record = db.get(ProjectFile, file_id)
    if not record: raise HTTPException(404, "File not found")
    path = UPLOAD_DIR / record.stored_filename
    if not path.exists(): raise HTTPException(404, "Stored file missing")
    return FileResponse(path, filename=record.original_filename, media_type=record.content_type or "application/octet-stream")


def refresh_invoice_status(db: Session, invoice_id: int):
    invoice = db.get(Invoice, invoice_id)
    if not invoice: return
    paid = db.query(func.coalesce(func.sum(Payment.amount), 0)).filter(Payment.invoice_id == invoice_id, Payment.status == "Confirmed").scalar() or 0
    if paid <= 0: invoice.status = "Pending"
    elif paid < invoice.total_amount: invoice.status = "Partially Paid"
    else: invoice.status = "Paid"
    db.commit()

@app.post("/api/invoices", response_model=InvoiceOut)
def create_invoice(payload: InvoiceCreate, db: Session = Depends(get_db)):
    if not db.get(Customer, payload.customer_id): raise HTTPException(404, "Customer not found")
    total = payload.amount + payload.tax_amount
    inv = Invoice(**payload.model_dump(), total_amount=total)
    db.add(inv); db.commit(); db.refresh(inv)
    return inv

@app.get("/api/invoices", response_model=list[InvoiceOut])
def list_invoices(customer_id: int | None = None, db: Session = Depends(get_db)):
    q = db.query(Invoice)
    if customer_id: q = q.filter(Invoice.customer_id == customer_id)
    return q.order_by(Invoice.created_at.desc()).all()

@app.post("/api/payments", response_model=PaymentOut)
def create_payment(payload: PaymentCreate, db: Session = Depends(get_db)):
    if not db.get(Customer, payload.customer_id): raise HTTPException(404, "Customer not found")
    if payload.invoice_id and not db.get(Invoice, payload.invoice_id): raise HTTPException(404, "Invoice not found")
    pay = Payment(**payload.model_dump())
    db.add(pay); db.commit(); db.refresh(pay)
    if pay.invoice_id: refresh_invoice_status(db, pay.invoice_id)
    return pay

@app.get("/api/payments", response_model=list[PaymentOut])
def list_payments(customer_id: int | None = None, db: Session = Depends(get_db)):
    q = db.query(Payment)
    if customer_id: q = q.filter(Payment.customer_id == customer_id)
    return q.order_by(Payment.created_at.desc()).all()

@app.get("/api/dashboard")
def dashboard(db: Session = Depends(get_db)):
    total_billed = db.query(func.coalesce(func.sum(Invoice.total_amount), 0)).scalar() or 0
    total_paid = db.query(func.coalesce(func.sum(Payment.amount), 0)).filter(Payment.status == "Confirmed").scalar() or 0
    work_domains = db.query(Customer.work_domain, func.count(Customer.id)).group_by(Customer.work_domain).all()
    industries = db.query(Customer.industry, func.count(Customer.id)).group_by(Customer.industry).all()
    latest_contacts = db.query(Customer).order_by(Customer.created_at.desc()).limit(8).all()
    recent_payments = db.query(Payment).order_by(Payment.created_at.desc()).limit(8).all()
    return {
        "counts": {
            "customers": db.query(Customer).count(),
            "enquiries": db.query(Enquiry).count(),
            "requirements": db.query(Requirement).count(),
            "files": db.query(ProjectFile).count(),
            "invoices": db.query(Invoice).count(),
            "payments": db.query(Payment).count(),
        },
        "billing": {
            "total_billed": round(total_billed, 2),
            "total_paid": round(total_paid, 2),
            "pending_payment": round(total_billed - total_paid, 2),
        },
        "work_domains": [{"name": k or "Unassigned", "count": v} for k, v in work_domains],
        "industries": [{"name": k or "Unassigned", "count": v} for k, v in industries],
        "latest_contacts": [{"id": c.id, "name": c.name, "email": c.email, "phone": c.phone, "work_domain": c.work_domain, "industry": c.industry} for c in latest_contacts],
        "recent_payments": [{"id": p.id, "amount": p.amount, "method": p.method, "status": p.status, "reference": p.reference, "customer_id": p.customer_id, "invoice_id": p.invoice_id} for p in recent_payments],
    }

@app.post("/api/seed")
def seed(db: Session = Depends(get_db)):
    if db.query(Customer).count() > 0:
        return {"ok": True, "message": "Already seeded"}
    c1 = Customer(name="Demo Rail Mobility Client", email="rail.demo@example.com", phone="+91 90000 00001", organization="Rail Mobility Lab", city="Chennai", industry="Railways", work_domain="NDE / Visual Inspection", notes="Demo account for track inspection and NDE support")
    c2 = Customer(name="Demo EV Startup", email="ev.demo@example.com", phone="+91 90000 00002", organization="EV Prototype Studio", city="Bengaluru", industry="EV / Mobility", work_domain="Additive Manufacturing / Material Selection", notes="Demo account for EV prototype design")
    db.add_all([c1, c2]); db.commit(); db.refresh(c1); db.refresh(c2)
    db.add(Requirement(customer_id=c1.id, title="Railway visual inspection fixture", service_area="Visual Inspection", description="Design a portable fixture for railway component inspection.", updated_notes="Initial requirement captured."))
    inv = Invoice(customer_id=c1.id, invoice_no="K2-2026-001", title="Consultancy discovery and CAD concept", amount=25000, tax_amount=4500, total_amount=29500, due_date="2026-07-15", status="Partially Paid", notes="Demo invoice")
    db.add(inv); db.commit(); db.refresh(inv)
    db.add(Payment(customer_id=c1.id, invoice_id=inv.id, amount=10000, method="UPI", reference="DEMO-UPI-001", status="Confirmed", payment_date="2026-06-26", notes="Demo partial payment"))
    db.commit(); refresh_invoice_status(db, inv.id)
    return {"ok": True, "message": "Demo records seeded"}
