from sqlalchemy import Boolean, Column, Integer, String, ForeignKey
from sqlalchemy.orm import relationship
from .database import Base

class User(Base):
    __tablename__ = "users"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=True)  # Added name field
    email = Column(String, unique=True, index=True)
    password = Column(String)
    is_active = Column(Boolean, default=True)

    # 1. Books authored by this user
    books = relationship("Book", back_populates="author")
    
    # 2. Reviews written by this user
    reviews = relationship("Review", back_populates="reviewer")
    
    # 3. Reading List items (Simplified to ONE relationship)
    reading_list_items = relationship("ReadingList", back_populates="user")

class Book(Base):
    __tablename__ = "books"
    id = Column(Integer, primary_key=True, index=True)
    title = Column(String, index=True, nullable=False)
    author_name = Column(String) # For books added by title/string
    description = Column(String)
    
    # Foreign key link to the User who created the entry
    author_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    
    # Relationships
    # FIXED: Added back_populates here to match User.books
    author = relationship("User", back_populates="books") 
    reviews = relationship("Review", back_populates="book")
    # Added this to allow ReadingList to see Book details
    reading_list_entries = relationship("ReadingList", back_populates="book")

class Review(Base):
    __tablename__ = "reviews"
    id = Column(Integer, primary_key=True, index=True)
    text = Column(String)
    rating = Column(Integer, nullable=False)
    
    book_id = Column(Integer, ForeignKey("books.id"), nullable=False)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    
    # Relationships
    book = relationship("Book", back_populates="reviews") 
    reviewer = relationship("User", back_populates="reviews")

# backend/models.py

class ReadingList(Base):
    __tablename__ = "reading_lists"
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"))
    book_id = Column(Integer, ForeignKey("books.id"), nullable=True) # Allow null if just adding by title
    
    # ADD THESE TWO LINES:
    title = Column(String) 
    author = Column(String)
    status = Column(String)
    user = relationship("User", back_populates="reading_list_items")
    book = relationship("Book", back_populates="reading_list_entries")