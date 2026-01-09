import os
import random
from datetime import datetime, timedelta
from sqlalchemy.orm import Session
from passlib.context import CryptContext
from jose import jwt, JWTError
from dotenv import load_dotenv

from core.services.password_service import validate_password
from model.models import User

# --------------------------------------------------
# Load environment variables
# --------------------------------------------------
load_dotenv()

ACCESS_SECRET = os.getenv("JWT_SECRET_KEY")
REFRESH_SECRET = os.getenv("JWT_REFRESH_SECRET_KEY")
ALGORITHM = "HS256"

ACCESS_MIN = int(os.getenv("ACCESS_TOKEN_EXPIRE_MINUTES", "60"))
REFRESH_DAYS = int(os.getenv("REFRESH_TOKEN_EXPIRE_DAYS", "7"))

# --------------------------------------------------
# Password hashing
# --------------------------------------------------
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

def hash_password(password: str) -> str:
    return pwd_context.hash(password)

def verify_password(password: str, hashed: str) -> bool:
    return pwd_context.verify(password, hashed)

# --------------------------------------------------
# JWT creation
# --------------------------------------------------
def create_tokens(user_id: int):
    now = datetime.utcnow()
    access = jwt.encode(
        {"sub": str(user_id), "type": "access", "exp": now + timedelta(minutes=ACCESS_MIN)},
        ACCESS_SECRET,
        algorithm=ALGORITHM,
    )
    refresh = jwt.encode(
        {"sub": str(user_id), "type": "refresh", "exp": now + timedelta(days=REFRESH_DAYS)},
        REFRESH_SECRET,
        algorithm=ALGORITHM,
    )
    return {"access_token": access, "refresh_token": refresh, "token_type": "bearer"}

# --------------------------------------------------
# Auth services
# --------------------------------------------------
OTP_EXP_MIN = 10

def _gen_otp() -> str:
    return f"{random.randint(100000,999999)}"

def register_user(db: Session, email: str, password: str) -> User:
    # check existing
    if db.query(User).filter(User.email == email).first():
        raise ValueError("Email already registered")
    validate_password(password)
    otp = _gen_otp()
    user = User(
        email=email,
        hashed_password=hash_password(password),
        otp_code=otp,
        otp_expires_at=datetime.utcnow() + timedelta(minutes=OTP_EXP_MIN),
        is_verified=False,
    )
    db.add(user)
    db.commit()          # <-- commit to persist
    db.refresh(user)     # <-- load generated fields
    return user  # send otp via email/SMS externally

def verify_otp(db: Session, email: str, otp: str) -> None:
    user = db.query(User).filter(User.email == email).first()
    if not user:
        raise ValueError("User not found")
    if user.is_verified:
        return
    if not user.otp_code or user.otp_code != otp:
        raise ValueError("Invalid OTP")
    if not user.otp_expires_at or datetime.utcnow() > user.otp_expires_at:
        raise ValueError("OTP expired")
    user.is_verified = True
    user.otp_code = None
    user.otp_expires_at = None
    db.commit()

def login_user(db: Session, email: str, password: str):
    user = db.query(User).filter(User.email == email).first()

    if not user or not verify_password(password, user.hashed_password):
        raise ValueError("Invalid credentials")
    if not user.is_verified:
        raise ValueError("Account not verified")

    return create_tokens(user.id)
