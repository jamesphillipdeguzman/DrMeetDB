#database.py
from sqlalchemy import create_engine 
from sqlalchemy.orm import sessionmaker, DeclarativeBase

# Use SQLite for testing
engine = create_engine('sqlite:///drmeet.db', echo=False)

# Create a session factory
SessionLocal = sessionmaker(bind=engine)

# Base class for my models
class Base(DeclarativeBase):
    pass


