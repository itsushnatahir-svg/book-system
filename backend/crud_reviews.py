from sqlalchemy.orm import Session
from . import models, schemas

def get_review(db: Session, review_id: int):
    return db.query(models.Review).filter(models.Review.id == review_id).first()

def create_review(db: Session, review: schemas.ReviewCreate, user_id: int):
    db_review = models.Review(**review.model_dump(), user_id=user_id)
    db.add(db_review)
    db.commit()
    db.refresh(db_review)
    return db_review

def update_review(db: Session, review_id: int, review_update: schemas.ReviewUpdate):
    db_review = get_review(db, review_id=review_id)
    if not db_review:
        return None

    if review_update.text is not None:
        db_review.text = review_update.text
    if review_update.rating is not None:
        db_review.rating = review_update.rating

    db.commit()
    db.refresh(db_review)
    return db_review

def delete_review(db: Session, review_id: int):
    db_review = get_review(db, review_id=review_id)
    if db_review:
        db.delete(db_review)
        db.commit()
        return True
    return False

def get_reviews_by_book_id(db: Session, book_id: int, skip: int = 0, limit: int = 100):
    return db.query(models.Review).filter(models.Review.book_id == book_id).offset(skip).limit(limit).all()