# app/main.py
from fastapi import FastAPI
from .routers import production, maintenance, quality, workforce, inventory
from .database import engine, Base
import os
from sqlalchemy.ext.asyncio import AsyncEngine

app = FastAPI(title="MOPS - Manufacturing Operations Platform")

# include routers
app.include_router(production.router)
app.include_router(maintenance.router)
# include others similarly...

# create tables on startup (for dev only)
@app.on_event("startup")
async def on_startup():
    # Create tables (sync version omitted); for production use Alembic migrations
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)

