# app/models.py
from sqlalchemy import Column, Integer, String, DateTime, Boolean, Float, ForeignKey, JSON
from sqlalchemy.orm import relationship
from .database import Base
import datetime

class ProductionBatch(Base):
    __tablename__ = "production_batches"
    id = Column(Integer, primary_key=True, index=True)
    line = Column(String, index=True)
    shift = Column(String)
    started_at = Column(DateTime, default=datetime.datetime.utcnow)
    ended_at = Column(DateTime, nullable=True)
    status = Column(String, default="running")

class Machine(Base):
    __tablename__ = "machines"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, unique=True, index=True)
    utilization = Column(Float, default=0.0)
    downtime_logs = Column(JSON, default=list)

class MaintenanceTicket(Base):
    __tablename__ = "maintenance_tickets"
    id = Column(Integer, primary_key=True, index=True)
    machine_id = Column(Integer, ForeignKey("machines.id"))
    status = Column(String, default="open")
    description = Column(String)
    created_at = Column(DateTime, default=datetime.datetime.utcnow)

class Inspection(Base):
    __tablename__ = "inspections"
    id = Column(Integer, primary_key=True, index=True)
    batch_id = Column(Integer, ForeignKey("production_batches.id"))
    defects = Column(JSON, default=list)
    inspector = Column(String)
    created_at = Column(DateTime, default=datetime.datetime.utcnow)

class Operator(Base):
    __tablename__ = "operators"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String)
    shift = Column(String)
    performance = Column(JSON, default=dict)

class RawMaterial(Base):
    __tablename__ = "raw_materials"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, unique=True)
    stock_level = Column(Integer, default=0)
    reorder_threshold = Column(Integer, default=10)
