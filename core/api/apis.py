from fastapi import FastAPI, Depends, HTTPException, APIRouter
from sqlalchemy.orm import Session
from pydantic import BaseModel

from schema.schemas import AuthResponse, LoginRequest, RegisterRequest, VerifyOtpRequest
from utils.db_connecton import get_db, engine, Base
from core.services.auth_service import register_user, login_user, verify_otp

# Create tables
Base.metadata.create_all(bind=engine)

app = FastAPI(title="Resume Parser API")

# Create router
router = APIRouter()



# --------------------------------------------------
# Auth Routes
# --------------------------------------------------
@router.post("/register", status_code=201)
def register(data: RegisterRequest, db: Session = Depends(get_db)):
    try:
        user = register_user(db, data.email, data.password)
        return {"message": "OTP sent", "user_id": user.id}
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))

@router.post("/login", response_model=AuthResponse)
def login(data: LoginRequest, db: Session = Depends(get_db)):
    try:
        tokens = login_user(db, data.email, data.password)
        return tokens
    except ValueError as e:
        raise HTTPException(status_code=401, detail=str(e))

@router.post("/verify-otp")
def verify_otp_endpoint(data: VerifyOtpRequest, db: Session = Depends(get_db)):
    try:
        verify_otp(db, data.email, data.otp)
        return {"message": "Account verified"}
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))

app.include_router(router)
