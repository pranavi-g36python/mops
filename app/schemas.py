# app/schemas.py
from pydantic import BaseModel
from typing import Optional, List, Dict
from datetime import datetime

class ProductionBatchCreate(BaseModel):
    line: str
    shift: str

class ProductionBatchOut(ProductionBatchCreate):
    id: int
    started_at: datetime
    status: str

    class Config:
        orm_mode = True

# ... similar small schemas for Machine, MaintenanceTicket, Inspection, Operator, RawMaterial
