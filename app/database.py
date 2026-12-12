from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base, sessionmaker
from app.core.config import settings


def get_engine(database_url: str = settings.DATABASE_URL):
    """Create a database engine using the configured connection."""
    return create_engine(database_url)


def get_sessionmaker(engine):
    """Configure the factory used to create database sessions."""
    return sessionmaker(
        autocommit=False,
        autoflush=False,
        bind=engine
    )


engine = get_engine()
SessionLocal = get_sessionmaker(engine)
Base = declarative_base()


def get_db():
    """Provide a database session and close it after each request."""
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
