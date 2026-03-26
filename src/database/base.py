from sqlalchemy.orm import declarative_base

"""
This module defines the base class for all database models using SQLAlchemy's declarative system.
The Base class is used as a base for all ORM models in the application, 
Allowing them to be mapped to database tables and interact with the database through SQLAlchemy's ORM features.
"""

Base = declarative_base()