from sqlalchemy.orm import Session
from . import models, schemas

def add_to_reading_list(db: Session, item: schemas.ReadingListCreate, user_id: int):
    # 1. Look for the book in the main 'books' table first
    db_book = db.query(models.Book).filter(models.Book.title == item.title).first()
    
    # 2. If it's not there, create it (we'll use 'Unknown' as a placeholder author if needed)
    if not db_book:
        db_book = models.Book(
            title=item.title,
            author_name=item.author if hasattr(item, 'author') else "Unknown",
            author_id=user_id  # Set the author_id to the current user
        )
        db.add(db_book)
        db.commit()
        db.refresh(db_book)

    # 3. Now add it to the user's specific Reading List using the ID we found/created
    new_entry = models.ReadingList(
        user_id=user_id,
        book_id=db_book.id,
        status=item.status
    )
    db.add(new_entry)
    db.commit()
    db.refresh(new_entry)
    return new_entry

def get_user_reading_list(db: Session, user_id: int):
    return db.query(models.ReadingList).filter(models.ReadingList.user_id == user_id).all()