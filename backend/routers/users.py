from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from .. import schemas, database, crud
from ..auth import security

# Dependency to get the database session
def get_db():
    db = database.SessionLocal()
    try:
        yield db
    finally:
        db.close()

router = APIRouter(prefix="/users", tags=["users"])

@router.get("/me", response_model=schemas.UserProfile)
def read_users_me(
    # This dependency validates the JWT and returns the user object
    current_user: schemas.User = Depends(security.get_current_active_user)
):
    """Returns the profile of the currently authenticated user."""
    return schemas.UserProfile(user_id=current_user.id, name=current_user.name, email=current_user.email)

@router.get("/{user_id}", response_model=schemas.UserProfile)
def read_user_profile(user_id: int, db: Session = Depends(get_db)):
    """Returns the profile of a user by ID."""
    db_user = crud.get_user(db, user_id=user_id)
    if db_user is None:
        raise HTTPException(status_code=404, detail="User not found")
    return schemas.UserProfile(user_id=db_user.id, name=db_user.name, email=db_user.email)

@router.patch("/{user_id}", response_model=schemas.UserProfile)
def update_user_profile(
    user_id: int,
    user_update: schemas.UserUpdate,
    current_user: schemas.User = Depends(security.get_current_active_user),
    db: Session = Depends(get_db)
):
    """Updates the profile of the current user (only name)."""
    if current_user.id != user_id:
        raise HTTPException(status_code=403, detail="Not authorized to update this profile")
    db_user = crud.get_user(db, user_id=user_id)
    if db_user is None:
        raise HTTPException(status_code=404, detail="User not found")
    updated_user = crud.update_user(db, db_user, user_update)
    return schemas.UserProfile(user_id=updated_user.id, name=updated_user.name, email=updated_user.email)
