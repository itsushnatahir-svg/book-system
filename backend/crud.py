from sqlalchemy.orm import Session
from . import models, schemas
from .auth import security # Ensure this import path is correct

# --- User CRUD ---

def get_user(db: Session, user_id: int):
    return db.query(models.User).filter(models.User.id == user_id).first()

# Crucial for login and token verification
def get_user_by_email(db: Session, email: str):
    """Fetches user object including the stored password hash."""
    return db.query(models.User).filter(models.User.email == email).first()

# Crucial for registration
def create_user(db: Session, user: schemas.UserCreate):
    # 1. Hash the password using the function from security.py
    hashed_password = security.get_password_hash(user.password)
    
    # 2. Instantiate the User model using the correct column name 'password'
    db_user = models.User(
        email=user.email,
        # NOTE: This must match the column name in models.py
        password=hashed_password, 
        is_active=True 
    )
    
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    return db_user

# --- Book CRUD (Keep existing functions below this line) ---
# In backend/crud.py

def get_review(db: Session, review_id: int):
    """Fetch a single review by ID to check ownership before editing/deleting."""
    return db.query(models.Review).filter(models.Review.id == review_id).first()

def update_review(db: Session, db_review: models.Review, review_update: schemas.ReviewUpdate):
    """Update the 'text' and 'rating' fields."""
    update_data = review_update.dict(exclude_unset=True)
    for key, value in update_data.items():
        setattr(db_review, key, value)
    
    db.commit()
    db.refresh(db_review)
    return db_review

def delete_review(db: Session, db_review: models.Review):
    """Remove the review from the database."""
    db.delete(db_review)
    db.commit()
    return True

# backend/crud.py

def create_user_reading_item(db: Session, item: schemas.ReadingListCreate, user_id: int):
    db_item = models.ReadingList(
        title=item.title,
        author=item.author,
        status=item.status,
        user_id=user_id
    )
    db.add(db_item)
    db.commit()
    db.refresh(db_item)
    return db_item


def create_user_book(db: Session, book: schemas.ReadingListCreate, user_id: int):
    """Saves the reading list entry to the database."""
    db_item = models.ReadingList(
        title=book.title,
        author=book.author,
        status=book.status,
        user_id=user_id
    )
    db.add(db_item)
    db.commit()
    db.refresh(db_item)
    return db_item

def get_reading_list_item(db: Session, item_id: int, user_id: int):
    """Fetch a single reading list item by ID, ensuring it belongs to the user."""
    return db.query(models.ReadingList).filter(
        models.ReadingList.id == item_id,
        models.ReadingList.user_id == user_id
    ).first()

def update_reading_list_item(db: Session, db_item: models.ReadingList, item_update: schemas.ReadingListUpdate):
    """Update the status of a reading list item."""
    update_data = item_update.dict(exclude_unset=True)
    for key, value in update_data.items():
        setattr(db_item, key, value)
    db.commit()
    db.refresh(db_item)
    return db_item

def delete_reading_list_item(db: Session, db_item: models.ReadingList):
    """Remove a reading list item from the database."""
    db.delete(db_item)
    db.commit()
    return True

# --- NEW: Fixed Order CRUD Functions ---

def add_to_tbr(db: Session, item: schemas.ReadingListAddTBR, user_id: int):
    """Add a book to TBR (To Be Read) list."""
    db_item = models.ReadingList(
        title=item.title,
        author=item.author,
        status="TBR",
        user_id=user_id
    )
    db.add(db_item)
    db.commit()
    db.refresh(db_item)
    return db_item

def move_to_current(db: Session, item_id: int, user_id: int):
    """Move a book from TBR to Currently Reading. Only allowed if status is 'TBR'."""
    db_item = db.query(models.ReadingList).filter(
        models.ReadingList.id == item_id,
        models.ReadingList.user_id == user_id
    ).first()
    if not db_item:
        return None
    if db_item.status != "TBR":
        raise ValueError("Can only move from TBR to Currently Reading")
    db_item.status = "Currently Reading"
    db.commit()
    db.refresh(db_item)
    return db_item

def complete_reading(db: Session, item_id: int, user_id: int):
    """Move a book from Currently Reading to History. Only allowed if status is 'Currently Reading'."""
    db_item = db.query(models.ReadingList).filter(
        models.ReadingList.id == item_id,
        models.ReadingList.user_id == user_id
    ).first()
    if not db_item:
        return None
    if db_item.status != "Currently Reading":
        raise ValueError("Can only complete from Currently Reading")
    db_item.status = "History"
    db.commit()
    db.refresh(db_item)
    return db_item

def get_grouped_reading_list(db: Session, user_id: int):
    """Get reading list grouped by status."""
    items = db.query(models.ReadingList).filter(models.ReadingList.user_id == user_id).all()
    grouped = {
        "tbr": [item for item in items if item.status == "TBR"],
        "currently_reading": [item for item in items if item.status == "Currently Reading"],
        "history": [item for item in items if item.status == "History"]
    }
    return grouped
