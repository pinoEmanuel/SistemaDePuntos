from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from fastapi.security import OAuth2PasswordRequestForm

from app.core.database import get_db
from app.schemas.auth import LoginRequest, TokenResponse
from app.services.authServices import loginService

router = APIRouter(prefix="/auth", tags=["Auth"])

@router.post("/login", response_model=TokenResponse)
def login(formData: OAuth2PasswordRequestForm = Depends(),
          db: Session = Depends(get_db)
):
    return loginService(
        email= formData.username,
        password= formData.password,
        db= db
    )