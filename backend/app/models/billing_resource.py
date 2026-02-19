from sqlalchemy import Column, ForeignKey, Integer, String, DateTime, Float, JSON
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from app.core.database import Base
from app.models.user_cloud import CloudAccount

class BillingRecord(Base):
    __tablename__ = "billing_records"

    id = Column(Integer, primary_key=True, index=True)
    account_id = Column(Integer, ForeignKey("cloud_accounts.id"))
    date = Column(DateTime(timezone=True), nullable=False)
    service_name = Column(String, nullable=False)
    cost = Column(Float, nullable=False)
    currency = Column(String, default="USD")
    recorded_at = Column(DateTime(timezone=True), server_default=func.now())

    account = relationship("CloudAccount", back_populates="billing_records")

class Resource(Base):
    __tablename__ = "resources"

    id = Column(Integer, primary_key=True, index=True)
    account_id = Column(Integer, ForeignKey("cloud_accounts.id"))
    resource_id = Column(String, nullable=False, index=True) # AWS ID or Azure ID
    name = Column(String)
    type = Column(String, nullable=False) # EC2, S3, VM, etc.
    region = Column(String, nullable=False)
    status = Column(String) # running, stopped, etc.
    tags = Column(JSON)
    metrics = Column(JSON) # CPU, Memory usage stats
    last_scanned = Column(DateTime(timezone=True), server_default=func.now())

    account = relationship("CloudAccount", back_populates="resources")
    optimizations = relationship("Optimization", back_populates="resource")

class Optimization(Base):
    __tablename__ = "optimizations"

    id = Column(Integer, primary_key=True, index=True)
    resource_id = Column(Integer, ForeignKey("resources.id"))
    type = Column(String, nullable=False) # Idle, Rightsizing, Unattached
    severity = Column(String, nullable=False) # Low, Medium, High
    description = Column(String, nullable=False)
    estimated_savings = Column(Float, nullable=False)
    status = Column(String, default="open") # open, dismissed, applied
    created_at = Column(DateTime(timezone=True), server_default=func.now())

    resource = relationship("Resource", back_populates="optimizations")
