import os,sys
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from src.config.config import settings


"""
This module sets up the database connection and session management for the application using SQLAlchemy. 
It creates an engine based on the database URL specified in the configuration and defines a session factory for creating database sessions. 
The SessionLocal class is used to create new sessions that can be used throughout the application to interact with the database.
"""

engine = create_engine(
    settings.DATABASE_URL,
    echo=False
)

SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine
)