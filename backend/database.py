# backend/database.py

from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
import os
from dotenv import load_dotenv

# Load environment variables from .env
load_dotenv()

# Use PostgreSQL in a real scenario, but for local start, SQLite is easier.
# Replace with your actual DB URL: os.getenv("DATABASE_URL")
SQLALCHEMY_DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///../sql_app.db")

engine = create_engine(
    SQLALCHEMY_DATABASE_URL, connect_args={"check_same_thread": False} # needed only for SQLite
)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

Base = declarative_base()

# Dependency to yield a session for each request
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()