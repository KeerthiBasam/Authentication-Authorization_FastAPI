# app/main.py

from fastapi import FastAPI
from app.db.database import engine
from app.db import models
from app.routers.auth_router import router as auth_router

app = FastAPI()

# Create tables
models.Base.metadata.create_all(bind=engine)

# Register routes
app.include_router(auth_router)
