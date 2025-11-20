import os
from typing import Generator
from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker, Session


# DB URL Config
DATABASE_URL = os.getenv(
    "DATABASE_URL",
    "DATABASE_URL=postgresql://summaryuser:summarypass@db:5432/summarization_db"
)


# SQLAlchemy Setup
engine = create_engine(
    DATABASE_URL,
    pool_size=10,  # Maintain a pool of 10 connections
    max_overflow=20,  # Allow up to 20 connections above pool_size
    pool_pre_ping=True,  # Check if connections are alive
    pool_recycle=3600,  # Recycle connections every hour
    echo=False  # Set to True for SQL query logging
)

# Session Factory
SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine
)

# Base class for models
Base = declarative_base()


# Dependency to get DB session
def get_db() -> Generator[Session, None, None]:
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
