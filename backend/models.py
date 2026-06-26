from sqlalchemy import Column, Integer, String, Text, DateTime, Float, ForeignKey
from sqlalchemy.orm import relationship
from datetime import datetime
from database import Base

class Customer(Base):
    __tablename__ = "customers"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(160), nullable=False)
    email = Column(String(160), nullable=False, index=True)
    phone = Column(String(80), nullable=True)
    organization = Column(String(180), nullable=True)
    city = Column(String(120), nullable=True)
    industry = Column(String(120), nullable=True)
    work_domain = Column(String(160), nullable=True)
    notes = Column(Text, nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow)
    requirements = relationship("Requirement", back_populates="customer", cascade="all, delete-orphan")
    files = relationship("ProjectFile", back_populates="customer", cascade="all, delete-orphan")
    invoices = relationship("Invoice", back_populates="customer", cascade="all, delete-orphan")
    payments = relationship("Payment", back_populates="customer", cascade="all, delete-orphan")

class Enquiry(Base):
    __tablename__ = "enquiries"
    id = Column(Integer, primary_key=True, index=True)
    full_name = Column(String(160), nullable=False)
    email = Column(String(160), nullable=False)
    phone = Column(String(80), nullable=False)
    organization = Column(String(180), nullable=True)
    city = Column(String(120), nullable=True)
    industry = Column(String(120), nullable=False)
    service_required = Column(String(180), nullable=False)
    project_stage = Column(String(120), nullable=False)
    timeline = Column(String(120), nullable=True)
    budget_range = Column(String(120), nullable=True)
    preferred_contact = Column(String(80), nullable=True)
    need_payment_link = Column(String(40), nullable=True)
    project_description = Column(Text, nullable=False)
    status = Column(String(80), default="New")
    created_at = Column(DateTime, default=datetime.utcnow)

class Requirement(Base):
    __tablename__ = "requirements"
    id = Column(Integer, primary_key=True, index=True)
    customer_id = Column(Integer, ForeignKey("customers.id"), nullable=False)
    title = Column(String(180), nullable=False)
    service_area = Column(String(180), nullable=True)
    description = Column(Text, nullable=False)
    updated_notes = Column(Text, nullable=True)
    status = Column(String(80), default="Open")
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow)
    customer = relationship("Customer", back_populates="requirements")

class ProjectFile(Base):
    __tablename__ = "project_files"
    id = Column(Integer, primary_key=True, index=True)
    customer_id = Column(Integer, ForeignKey("customers.id"), nullable=False)
    category = Column(String(120), nullable=False)
    original_filename = Column(String(255), nullable=False)
    stored_filename = Column(String(255), nullable=False)
    content_type = Column(String(120), nullable=True)
    size_bytes = Column(Integer, nullable=False)
    notes = Column(Text, nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow)
    customer = relationship("Customer", back_populates="files")

class Invoice(Base):
    __tablename__ = "invoices"
    id = Column(Integer, primary_key=True, index=True)
    customer_id = Column(Integer, ForeignKey("customers.id"), nullable=False)
    invoice_no = Column(String(80), nullable=False, unique=True)
    title = Column(String(180), nullable=False)
    amount = Column(Float, nullable=False)
    tax_amount = Column(Float, default=0.0)
    total_amount = Column(Float, nullable=False)
    due_date = Column(String(40), nullable=True)
    status = Column(String(80), default="Pending")
    notes = Column(Text, nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow)
    customer = relationship("Customer", back_populates="invoices")
    payments = relationship("Payment", back_populates="invoice")

class Payment(Base):
    __tablename__ = "payments"
    id = Column(Integer, primary_key=True, index=True)
    customer_id = Column(Integer, ForeignKey("customers.id"), nullable=False)
    invoice_id = Column(Integer, ForeignKey("invoices.id"), nullable=True)
    amount = Column(Float, nullable=False)
    method = Column(String(80), nullable=False)
    reference = Column(String(160), nullable=True)
    status = Column(String(80), default="Confirmed")
    payment_date = Column(String(40), nullable=True)
    notes = Column(Text, nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow)
    customer = relationship("Customer", back_populates="payments")
    invoice = relationship("Invoice", back_populates="payments")
