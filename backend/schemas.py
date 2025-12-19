from pydantic import BaseModel, EmailStr, Field
# --- FIX: Import Optional ---
from typing import Optional, List

# --- Base Schemas ---
class UserBase(BaseModel):
    name: Optional[str] = None  # Added name field
    email: EmailStr
    is_active: bool = True

# --- Create Schema (for registration input) ---
class UserCreate(UserBase):
    password: str

# --- Full User Schema (for API responses) ---
# NOTE: This must be named 'User' to resolve the error in security.py
class User(UserBase):
    id: int
    
    class Config:
        from_attributes = True 

# --- Token Schemas ---
class Token(BaseModel):
    access_token: str
    token_type: str

class TokenData(BaseModel):
    username: Optional[str] = None


# Add this to backend/schemas.py
class LoginRequest(BaseModel):
    email: EmailStr  # or username: str, depending on your convention
    password: str

class AuthorProfile(BaseModel):
    # This minimal schema ensures we don't expose the author's hashed password
    id: int
    email: EmailStr
    
    class Config:
        from_attributes = True

# --- NEW: Book Schemas ---

class BookBase(BaseModel):
    title: str
    description: Optional[str] = None

class BookCreate(BookBase):
    # We do NOT include author_id here; it will be retrieved from the logged-in user's token.
    pass

class Book(BookBase):
    id: int
    author_id: int
    
    # We embed the AuthorProfile schema when returning a book
    author: AuthorProfile 
    
    class Config:
        from_attributes = True

class ReviewBase(BaseModel):
    # This is the data the user submits
    # The book_id is required to link the review
    book_id: int
    text: str
    # Rating must be an integer between 1 and 5
    rating: int = Field(..., ge=1, le=5)
    
class ReviewCreate(ReviewBase):
    pass # No change from ReviewBase for creation

class ReviewUpdate(BaseModel):
    # Optional fields for updating a review
    text: Optional[str] = None
    rating: Optional[int] = Field(None, ge=1, le=5)

class Review(ReviewBase):
    # The data returned to the client
    id: int
    user_id: int

    # We will embed a minimal User schema for who wrote the review
    user: Optional[AuthorProfile] = None # Re-using the minimal AuthorProfile schema for the reviewer

    class Config:
        from_attributes = True

# --- NEW: Schema for Listing Reviews on a Book ---
# We'll use this later for the GET /books/{book_id}/reviews endpoint
class ReviewList(Review):
    # This inherits the Review fields but we'll use it specifically for lists
    # It explicitly includes the book ID for clarity, though it's in ReviewBase
    pass

class ReadingListBase(BaseModel):
    title: str    # Now the frontend can send "The Cruel Prince"
    author: str   # And "Holly Black"
    status: str   # And "Want to Read"

class ReadingListCreate(ReadingListBase):
    pass

class ReadingListUpdate(BaseModel):
    status: str

class ReadingList(ReadingListBase):
    id: int
    user_id: int

    class Config:
        from_attributes = True

# --- NEW: Schema for adding to TBR (only title and author, status defaults to 'TBR') ---
class ReadingListAddTBR(BaseModel):
    title: str
    author: str

# --- NEW: Schema for grouped reading list response ---
class ReadingListGrouped(BaseModel):
    tbr: List[ReadingList]
    currently_reading: List[ReadingList]
    history: List[ReadingList]

# --- User Update Schema ---
class UserUpdate(BaseModel):
    name: Optional[str] = None

# --- User Profile Schema for GET response ---
class UserProfile(BaseModel):
    user_id: int
    name: Optional[str] = None
    email: EmailStr

    class Config:
        from_attributes = True
