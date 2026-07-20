from fastapi import FastAPI, Depends, HTTPException, status, UploadFile, File
from fastapi.middleware.cors import CORSMiddleware
from fastapi.security import OAuth2PasswordBearer
from sqlalchemy.orm import Session
from datetime import timedelta
from jose import JWTError, jwt
from passlib.context import CryptContext
import os
import uuid
from typing import List, Optional

from .core.config import settings
from .core.security import create_access_token
from .crud import user as user_crud, job as job_crud, payment as payment_crud
from .models import schemas, models
from .database import SessionLocal, engine
from .api import auth, translation, forum, payment

# Initialize FastAPI
app = FastAPI(
    title="AutoSubVN API",
    description="API cho hệ thống dịch phim tự động",
    version="1.0.0",
    docs_url="/api/docs",
    redoc_url="/api/redoc"
)

# CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["https://your-vercel-frontend.vercel.app"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Database
models.Base.metadata.create_all(bind=engine)

# Include routers
app.include_router(auth.router, prefix="/api/auth")
app.include_router(translation.router, prefix="/api/translation")
app.include_router(forum.router, prefix="/api/forum")
app.include_router(payment.router, prefix="/api/payment")

# Default admin
@app.on_event("startup")
def create_default_admin(db: Session = Depends(SessionLocal)):
    if not db.query(models.User).filter(models.User.username == "huyadmin").first():
        hashed = settings.PASSWORD_CONTEXT.hash("admin")
        admin = models.User(
            username="huyadmin",
            email="admin@autosub.vn",
            hashed_password=hashed,
            role="admin",
            balance=999999,
            membership_days=3650
        )
        db.add(admin)
        db.commit()
