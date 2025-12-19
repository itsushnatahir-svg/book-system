from sqlalchemy.orm import Session
from . import models, schemas
from .auth import security

# --- 1. Create a New Book ---
def create_book(db: Session, book: schemas.BookCreate, author_id: int):
    """
    Creates a new Book linked to the specified author_id (the logged-in user).
    """
    db_book = models.Book(
        title=book.title,
        description=book.description,
        author_id=author_id
    )
    
    db.add(db_book)
    db.commit()
    db.refresh(db_book)
    
    return db_book

# --- 2. Get a Single Book by ID ---
def get_book(db: Session, book_id: int):
    """
    Fetches a single book by its ID, including the author information.
    """
    return db.query(models.Book).filter(models.Book.id == book_id).first()

# --- 3. Get a List of Books ---
def get_books(db: Session, skip: int = 0, limit: int = 100):
    """
    Fetches a list of books with pagination.
    """
    return db.query(models.Book).offset(skip).limit(limit).all()

# --- Future: Delete Book (Placeholder) ---
def delete_book(db: Session, book_id: int):
    db_book = db.query(models.Book).filter(models.Book.id == book_id).first()
    if db_book:
         db.delete(db_book)
         db.commit()
    return db_book