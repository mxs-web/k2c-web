from pydantic import BaseModel, EmailStr
from typing import Optional
from datetime import datetime

class CustomerCreate(BaseModel):
    name: str
    email: str
    phone: Optional[str] = None
    organization: Optional[str] = None
    city: Optional[str] = None
    industry: Optional[str] = None
    work_domain: Optional[str] = None
    notes: Optional[str] = None

class CustomerOut(CustomerCreate):
    id: int
    created_at: datetime
    class Config:
        from_attributes = True

class EnquiryCreate(BaseModel):
    full_name: str
    email: str
    phone: str
    organization: Optional[str] = None
    city: Optional[str] = None
    industry: str
    service_required: str
    project_stage: str
    timeline: Optional[str] = None
    budget_range: Optional[str] = None
    preferred_contact: Optional[str] = None
    need_payment_link: Optional[str] = None
    project_description: str

class EnquiryOut(EnquiryCreate):
    id: int
    status: str
    created_at: datetime
    class Config:
        from_attributes = True

class RequirementCreate(BaseModel):
    customer_id: int
    title: str
    service_area: Optional[str] = None
    description: str
    updated_notes: Optional[str] = None
    status: Optional[str] = "Open"

class RequirementUpdate(BaseModel):
    title: Optional[str] = None
    service_area: Optional[str] = None
    description: Optional[str] = None
    updated_notes: Optional[str] = None
    status: Optional[str] = None

class RequirementOut(BaseModel):
    id: int
    customer_id: int
    title: str
    service_area: Optional[str]
    description: str
    updated_notes: Optional[str]
    status: str
    created_at: datetime
    updated_at: datetime
    class Config:
        from_attributes = True

class InvoiceCreate(BaseModel):
    customer_id: int
    invoice_no: str
    title: str
    amount: float
    tax_amount: float = 0
    due_date: Optional[str] = None
    notes: Optional[str] = None

class InvoiceOut(BaseModel):
    id: int
    customer_id: int
    invoice_no: str
    title: str
    amount: float
    tax_amount: float
    total_amount: float
    due_date: Optional[str]
    status: str
    notes: Optional[str]
    created_at: datetime
    class Config:
        from_attributes = True

class PaymentCreate(BaseModel):
    customer_id: int
    invoice_id: Optional[int] = None
    amount: float
    method: str
    reference: Optional[str] = None
    status: str = "Confirmed"
    payment_date: Optional[str] = None
    notes: Optional[str] = None

class PaymentOut(PaymentCreate):
    id: int
    created_at: datetime
    class Config:
        from_attributes = True

class ProjectFileOut(BaseModel):
    id: int
    customer_id: int
    category: str
    original_filename: str
    stored_filename: str
    content_type: Optional[str]
    size_bytes: int
    notes: Optional[str]
    created_at: datetime
    class Config:
        from_attributes = True
