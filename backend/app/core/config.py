
import os
from pydantic import BaseModel

class Settings(BaseModel):
    database_url: str = os.getenv("DATABASE_URL", "postgresql://postgres:admin@localhost:5432/nuxt_cms")
    env: str = os.getenv("ENV", "development")

settings = Settings()
