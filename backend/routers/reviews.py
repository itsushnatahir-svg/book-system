from typing import List
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from ..database import get_db
from .. import models, schemas
from ..auth import security
from ..crud_reviews import create_review, update_review, delete_review, get_reviews_by_book_id

router = APIRouter(
    prefix="/reviews",
    tags=['Reviews']
)

# --- 1. Add Review (POST /reviews) ---
@router.post("", response_model=schemas.Review, status_code=status.HTTP_201_CREATED)
def create_review_endpoint(
    review: schemas.ReviewCreate,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(security.get_current_active_user)
):
    return create_review(db=db, review=review, user_id=current_user.id)

# --- 2. Edit Review (PATCH /reviews/{review_id}) ---
@router.patch("/{review_id}", response_model=schemas.Review)
def update_review_endpoint(
    review_id: int,
    review_update: schemas.ReviewUpdate,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(security.get_current_active_user)
):
    """Allows the owner to edit a review."""
    db_review = update_review(db, review_id=review_id, review_update=review_update)

    if not db_review:
        raise HTTPException(status_code=404, detail="Review not found")

    # Ownership Check
    if db_review.user_id != current_user.id:
        raise HTTPException(status_code=403, detail="Not authorized to edit this review")

    return db_review

# --- 3. Delete Review (DELETE /reviews/{review_id}) ---
@router.delete("/{review_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_review_endpoint(review_id: int, db: Session = Depends(get_db), current_user: models.User = Depends(security.get_current_active_user)):
    db_review = db.query(models.Review).filter(models.Review.id == review_id).first()

    if not db_review:
        raise HTTPException(status_code=404, detail="Review not found")

    # Ownership Check
    if db_review.user_id != current_user.id:
        raise HTTPException(status_code=403, detail="Not authorized to delete this review")

    delete_review(db, review_id)
    return None

# --- 4. Get Reviews for a Book ---
@router.get("/books/{book_id}", response_model=List[schemas.Review])
def read_reviews_for_book(book_id: int, db: Session = Depends(get_db)):
    return get_reviews_by_book_id(db, book_id)
