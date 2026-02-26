from pydantic_settings import BaseSettings  # <<--- mudou
from functools import lru_cache

class Settings(BaseSettings):
    DATABASE_URL: str = "postgresql://postgres:123456789@localhost:5432/esus"

    class Config:
        env_file = ".env"  # se quiser ler variáveis do .env

@lru_cache()
def get_settings():
    return Settings()

settings = get_settings()