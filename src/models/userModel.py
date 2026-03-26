from sqlalchemy import (
    Column, 
    Integer,
    String, 
    DateTime
)

from sqlalchemy.orm import relationship
from datetime import datetime
from src.database.base import Base


"""
This module defines the UserModel class, which represents the structure of the "users" table in the database.
The UserModel class inherits from the Base class defined in the database.base module, allowing it to be mapped to a database table using SQLAlchemy's ORM features. 
The UserModel class includes columns for id, email, password_hash, role, created_at, and updated_at, as well as a relationship to the BlogModel class representing the blogs authored by the user. 
The __repr__ method provides a string representation of the UserModel instance for easier debugging and logging.

"""


class UserModel(Base):

    __tablename__ = "users"

    id = Column(
        Integer,
        primary_key=True,
        index=True
    )
    email = Column(
        String(255),
        unique=True,
        index=True,
        nullable=False
    )
    password_hash = Column(
        String(255),
        nullable=False
    )
    role = Column(
        String(50),
        default="user"
    )
    created_at = Column(
        DateTime,
        default=datetime.utcnow
    )
    updated_at = Column(
        DateTime,
        default=datetime.utcnow,
        onupdate=datetime.utcnow
    )
    # relationships
    blogs = relationship(
        "BlogModel",
        back_populates="author",
        cascade="all, delete-orphan"
    )

    def __repr__(self):
        return f"<UserModel(id={self.id}, email='{self.email}', role='{self.role}')>"




    