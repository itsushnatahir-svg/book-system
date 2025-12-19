import os

class Settings:
    # --- JWT Settings ---
    # The SECRET_KEY is used for signing and verifying JWT tokens.
    # It is crucial that this is kept secret and ideally loaded from an environment variable.
    # The os.getenv() checks your .env file (which you load in main.py) first.
    SECRET_KEY: str = os.getenv("SECRET_KEY", "THIS_IS_A_VERY_INSECURE_DEFAULT_SECRET") 
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 30
    
    # --- Database Settings (Optional, but good practice) ---
    # DATABASE_URL: str = os.getenv("DATABASE_URL", "sqlite:///./sql_app.db")
    pass

settings = Settings()