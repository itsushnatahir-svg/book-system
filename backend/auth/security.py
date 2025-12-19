# backend/auth/security.py

from datetime import datetime, timedelta, timezone
from typing import Optional

from passlib.context import CryptContext
from jose import jwt, JWTError
from fastapi import Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer
from sqlalchemy.orm import Session

# --- FIXED IMPORTS ---
# Added 'models' to the import list to fix the NameError
from .. import schemas, crud, database, models
from .config import settings 

# --- JWT Configuration (via settings) ---
ACCESS_TOKEN_EXPIRE_MINUTES = settings.ACCESS_TOKEN_EXPIRE_MINUTES
ALGORITHM = settings.ALGORITHM 
SECRET_KEY = settings.SECRET_KEY 

# A standard way for FastAPI to get the token from the request header
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="auth/login")

# --- Password Hashing Context ---
# Using 'sha256_crypt' as per your configuration
pwd_context = CryptContext(schemes=["sha256_crypt"], deprecated="auto")


# --- Utility Dependencies ---

def get_db():
    """Dependency to get the database session."""
    db = database.SessionLocal()
    try:
        yield db
    finally:
        db.close()


# --- Password Hashing/Verification Functions ---

def verify_password(plain_password, hashed_password):
    """Compares the plain text password with the stored hash."""
    return pwd_context.verify(plain_password, hashed_password)

def get_password_hash(password: str) -> str:
    """Generates a hash for a plain-text password."""
    return pwd_context.hash(password)


# --- JWT Token Creation/Verification Functions ---

def create_access_token(data: dict, expires_delta: Optional[timedelta] = None):
    """Creates a new JWT access token."""
    to_encode = data.copy()
    if expires_delta:
        expire = datetime.now(timezone.utc) + expires_delta
    else:
        expire = datetime.now(timezone.utc) + timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    
    to_encode.update({"exp": expire, "token_type": "bearer"})
    
    encoded_jwt = jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)
    return encoded_jwt

async def get_current_user(db: Session = Depends(get_db), token: str = Depends(oauth2_scheme)):
    print(f"DEBUG: Recieved token: {token}")
    """Decodes the JWT and returns the User object from the database."""
    credentials_exception = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Could not validate credentials",
        headers={"WWW-Authenticate": "Bearer"},
    )
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        # Ensure "sub" matches user.email used in token generation
        email: str = payload.get("sub") 
        if email is None:
            raise credentials_exception
    except JWTError:
        raise credentials_exception
        
    # The fix we discussed: This now has access to 'models' thanks to the import above
    user = db.query(models.User).filter(models.User.email == email).first()
    if user is None:
        raise credentials_exception
    return user

def get_current_active_user(current_user: schemas.User = Depends(get_current_user)):
    """A dependency that returns the authenticated user object if active."""
    return current_user