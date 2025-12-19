from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from ..database import get_db
from .. import schemas, models
from ..auth.dependencies import get_current_user
from .. import crud

router = APIRouter(prefix="/reading-list", tags=["Reading List"])

@router.post("/tbr", response_model=schemas.ReadingList)
def add_to_tbr(
    book: schemas.ReadingListAddTBR,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_user)
):
    return crud.add_to_tbr(db=db, item=book, user_id=current_user.id)

@router.patch("/{book_id}/move-to-current", response_model=schemas.ReadingList)
def move_to_current(
    book_id: int,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_user)
):
    return crud.move_to_current(db, book_id, current_user.id)

@router.patch("/{book_id}/complete", response_model=schemas.ReadingList)
def complete_reading(
    book_id: int,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_user)
):
    return crud.complete_reading(db, book_id, current_user.id)

@router.get("/grouped", response_model=schemas.ReadingListGrouped)
def get_grouped_reading_list(
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_user)
):
    return crud.get_grouped_reading_list(db, current_user.id)

@router.post("/", response_model=schemas.ReadingList)
def add_book(
    book: schemas.ReadingListCreate,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_user)
):
    return crud.create_user_book(db=db, book=book, user_id=current_user.id)

@router.get("/", response_model=List[schemas.ReadingList])
def get_my_list(
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_user)
):
    return db.query(models.ReadingList).filter(models.ReadingList.user_id == current_user.id).all()

@router.delete("/{book_id}")
def delete_book(
    book_id: int,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_user)
):
    item = crud.get_reading_list_item(db, book_id, current_user.id)
    if not item:
        raise HTTPException(status_code=404, detail="Book not found in your reading list")
    crud.delete_reading_list_item(db, item)
    return {"message": "Book deleted from reading list"}

@router.patch("/{book_id}", response_model=schemas.ReadingList)
def update_book_status(
    book_id: int,
    item_update: schemas.ReadingListUpdate,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_user)
):
    item = crud.get_reading_list_item(db, book_id, current_user.id)
    if not item:
        raise HTTPException(status_code=404, detail="Book not found in your reading list")
    return crud.update_reading_list_item(db, item, item_update)
