from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.core.database import get_db
from schemas.auth import LoginRequest, TokenResponse
from services.authServices import loginService

router = APIRouter(prefix="/auth", tags=["Auth"])

@router.post("/login", response_model=TokenResponse)
def login(data: LoginRequest, db: Session = Depends(get_db)):
    return loginService(data, db)