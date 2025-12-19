from fastapi import APIRouter, Depends, status, HTTPException
from fastapi.security import OAuth2PasswordRequestForm
from sqlalchemy.orm import Session
from datetime import timedelta
from typing import Annotated

# --- FIXED ABSOLUTE IMPORTS ---
from backend import schemas, crud  # Import the modules
from backend.auth.security import verify_password, create_access_token, ACCESS_TOKEN_EXPIRE_MINUTES
from backend.database import get_db  # No more ".." dots
# ------------------------------

router = APIRouter(
    prefix="/auth",
    tags=["Authentication"],
)

# Dependency to get the database session
def get_db_session():
    return Depends(get_db) 

# --- The Authentication Logic ---
def authenticate_user(db: Session, email: str, password: str):
    user = crud.get_user_by_email(db, email=email) # Use crud. prefix

    if not user:
        return False

    if not verify_password(password, user.password):
        return False
        
    return user

# --- 1. Register User ---
@router.post("/register", response_model=schemas.AuthorProfile, status_code=status.HTTP_201_CREATED)
def register_user(user: schemas.UserCreate, db: Session = Depends(get_db)):
    db_user = crud.get_user_by_email(db, email=user.email)
    if db_user:
        raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail="Email already registered")

    new_user = crud.create_user(db=db, user=user)
    return new_user

# --- 2. Login ---
@router.post("/login", response_model=schemas.Token)
def login_for_access_token(
    form_data: Annotated[OAuth2PasswordRequestForm, Depends()], 
    db: Session = Depends(get_db)
):
    user = authenticate_user(db, email=form_data.username, password=form_data.password)
    
    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect email or password",
            headers={"WWW-Authenticate": "Bearer"},
        )
        
    access_token_expires = timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    access_token = create_access_token(
        data={"sub": user.email}, 
        expires_delta=access_token_expires
    )
    
    return {"access_token": access_token, "token_type": "bearer"}