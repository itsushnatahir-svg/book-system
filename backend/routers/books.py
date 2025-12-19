from fastapi import APIRouter, Depends, status, HTTPException
from sqlalchemy.orm import Session
from typing import List

from ..database import get_db
from .. import schemas
from .. import crud_books # Import the new CRUD file
from .. import models
from ..auth import security

router = APIRouter(
    prefix="/books",
    tags=["Books"]
)

# Dependency to get the current active user, securing the route
def get_current_user(current_user: schemas.User = Depends(security.get_current_active_user)):
    return current_user


# --- 1. Create a Book (Protected Route) ---
@router.post("", response_model=schemas.Book, status_code=status.HTTP_201_CREATED)
def create_book_for_user(
    book: schemas.BookCreate,
    # The current_user dependency provides the user object, including their ID
    current_user: schemas.User = get_current_user(),
    db: Session = Depends(get_db)
):
    """
    Allows a logged-in user to create a new book. The author_id is automatically 
    set to the ID of the current_user.
    """
    # Use the current_user's ID as the author_id
    return crud_books.create_book(db=db, book=book, author_id=current_user.id)


# --- 2. View All Books (Public Route) ---
@router.get("/", response_model=List[schemas.Book])
def read_books(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    """
    Returns a list of all books in the catalog.
    """
    books = crud_books.get_books(db, skip=skip, limit=limit)
    return books


# --- 3. View Single Book (Public Route) ---
@router.get("/{book_id}", response_model=schemas.Book)
def read_book(book_id: int, db: Session = Depends(get_db)):
    """
    Returns the details for a single book by ID.
    """
    db_book = crud_books.get_book(db, book_id=book_id)
    if db_book is None:
        raise HTTPException(status_code=404, detail="Book not found")
    return db_book

@router.delete("/{book_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_book(book_id: int, db: Session = Depends(get_db), current_user: schemas.User = Depends(security.get_current_active_user)):
    # Find the book
    book_query = db.query(models.Book).filter(models.Book.id == book_id)
    book = book_query.first()

    if book is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Book not found")

    # Optional: Only allow the owner to delete their own books
    # if book.owner_id != current_user.id:
    #     raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="Not authorized")

    book_query.delete(synchronize_session=False)
    db.commit()
    return None
