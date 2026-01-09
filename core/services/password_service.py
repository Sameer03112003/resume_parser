import os
import re
from datetime import datetime, timedelta
from typing import Tuple
from jose import jwt, JWTError
from passlib.context import CryptContext
from dotenv import load_dotenv

load_dotenv()

# Config
ALGORITHM = "HS256"
RESET_SECRET = os.getenv("JWT_RESET_SECRET_KEY", os.getenv("JWT_SECRET_KEY"))
RESET_MIN = int(os.getenv("RESET_TOKEN_EXPIRE_MINUTES", "30"))

# Password policy
MIN_LEN = 8
MAX_LEN = 64

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto", bcrypt__truncate_error=False)

def validate_password(password: str) -> None:
    if not isinstance(password, str):
        raise ValueError("Password must be a string")
    if len(password) < MIN_LEN:
        raise ValueError(f"Password must be at least {MIN_LEN} characters")
    if len(password) > MAX_LEN:
        raise ValueError("Password too long (max 64 characters)")
    if not re.search(r"[A-Za-z]", password):
        raise ValueError("Password must contain at least one letter")
    if not re.search(r"[0-9]", password):
        raise ValueError("Password must contain at least one number")
    if not re.search(r"[!@#$%^&*(),.?\":{}|<>_\-+=\[\]\\;'/`~]", password):
        raise ValueError("Password must contain at least one special character")

def hash_password(password: str) -> str:
    validate_password(password)
    return pwd_context.hash(password[:72])

def verify_password(password: str, hashed: str) -> bool:
    return pwd_context.verify(password, hashed)

def create_reset_token(user_id: int) -> str:
    now = datetime.utcnow()
    return jwt.encode(
        {"sub": str(user_id), "type": "reset", "exp": now + timedelta(minutes=RESET_MIN)},
        RESET_SECRET,
        algorithm=ALGORITHM,
    )

def verify_reset_token(token: str) -> int:
    try:
        payload = jwt.decode(token, RESET_SECRET, algorithms=[ALGORITHM])
        if payload.get("type") != "reset":
            raise ValueError("Invalid token type")
        return int(payload["sub"])
    except JWTError:
        raise ValueError("Invalid or expired reset token")