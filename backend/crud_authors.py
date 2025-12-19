from sqlalchemy.orm import Session
from . import models

def get_author_profile(db: Session, author_id: int):
    """Get author profile with basic info."""
    author = db.query(models.User).filter(models.User.id == author_id).first()
    if not author:
        return None

    return {
        "author": {
            "id": author.id,
            "email": author.email,
            "name": author.name
        }
    }

def get_author_books(db: Session, author_id: int):
    """Get all books by an author."""
    return db.query(models.Book).filter(models.Book.author_id == author_id).all()
