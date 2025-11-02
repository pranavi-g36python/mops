# app/crud.py
from sqlalchemy import select, insert
from sqlalchemy.ext.asyncio import AsyncSession
from . import models, schemas

async def create_batch(db: AsyncSession, batch: schemas.ProductionBatchCreate):
    obj = models.ProductionBatch(line=batch.line, shift=batch.shift)
    db.add(obj)
    await db.commit()
    await db.refresh(obj)
    return obj

async def list_batches(db: AsyncSession, limit=50):
    q = await db.execute(select(models.ProductionBatch).limit(limit))
    return q.scalars().all()

# create machine, tickets, inspections, etc. similarly
