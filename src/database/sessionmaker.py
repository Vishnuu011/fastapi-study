import os,sys
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from src.config.config import settings

engine = create_engine(
    settings.DATABASE_URL,
    echo=False
)

Sessionmaker = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine
)