from fastapi import FastAPI
from .database import engine
from .models import Base
from fastapi.middleware.cors import CORSMiddleware

# 1. Corrected Imports: Make sure reading_list is here
from .routers import auth, books, reviews, reading_list, users, authors

# Create database tables
Base.metadata.create_all(bind=engine)

app = FastAPI(title="Book Review API", redirect_slashes=False)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173", "http://localhost:5175"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# 2. Register Routers (Ensure the names match the imports above)
app.include_router(auth.router)
app.include_router(books.router)
app.include_router(reviews.router)
app.include_router(reading_list.router) # Full command: include_router
app.include_router(users.router)
app.include_router(authors.router, prefix="/authors", tags=["authors"])

@app.get("/")
def root():
    return {"message": "Welcome to the Book Review API"}
