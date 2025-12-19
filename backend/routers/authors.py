from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List

from ..database import get_db
from .. import schemas
from ..crud_authors import get_author_profile, get_author_books

router = APIRouter(
    prefix="/authors",
    tags=["Authors"]
)

@router.get("/{author_id}", response_model=schemas.AuthorProfile)
def read_author_profile(author_id: int, db: Session = Depends(get_db)):
    """Get author profile."""
    result = get_author_profile(db, author_id)
    if not result:
        raise HTTPException(status_code=404, detail="Author not found")
    return result["author"]

@router.get("/{author_id}/books", response_model=List[schemas.Book])
def read_author_books(author_id: int, db: Session = Depends(get_db)):
    """Get all books by an author."""
    books = get_author_books(db, author_id)
    return books
