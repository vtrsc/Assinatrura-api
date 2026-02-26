from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base
from core.configs import settings

engine = create_engine(
    settings.DATABASE_URL,
    echo=True
)

SessionLocal = sessionmaker(
    bind=engine,
    autocommit=False,
    autoflush=False
)

# 👇 ESTA LINHA ESTAVA FALTANDO
Base = declarative_base()
