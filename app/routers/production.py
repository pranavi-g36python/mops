# app/routers/production.py
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from ..database import get_db
from .. import crud, schemas

router = APIRouter(prefix="/api/production", tags=["production"])

@router.post("/batches", response_model=schemas.ProductionBatchOut)
async def create_batch(batch: schemas.ProductionBatchCreate, db: AsyncSession = Depends(get_db)):
    return await crud.create_batch(db, batch)

@router.get("/batches")
async def list_batches(db: AsyncSession = Depends(get_db)):
    return await crud.list_batches(db)
