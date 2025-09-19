import os
from pydantic_settings import BaseSettings  # ✅ correct for v2

class Settings(BaseSettings):
    DATABASE_URL: str = os.getenv(
        "DATABASE_URL",
        "postgresql+psycopg2://chat_user:mypassword123@localhost:5432/chat_db"
    )

settings = Settings()
