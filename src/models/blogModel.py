from sqlalchemy import (
    Column, 
    Integer,
    String, 
    DateTime,
    ForeignKey,
    Text
)

from sqlalchemy.orm import relationship
from datetime import datetime
from src.database.base import Base

"""
This module defines the BlogModel class, which represents the structure of the "blogs" table in the database.
The BlogModel class inherits from the Base class defined in the database.base module, allowing it to
be mapped to a database table using SQLAlchemy's ORM features. 
The BlogModel class includes columns for id, title, slug, content, author_id, created_at, and updated_at, as well as a relationship to the UserModel class representing the author of the blog post. 
The __repr__ method provides a string representation of the BlogModel instance for easier debugging and logging.
"""


class BlogModel(Base):

    __tablename__ = "blogs"

    id = Column(
        Integer,
        primary_key=True,
        index=True
    )
    title = Column(
        String,
        index=True
    )
    slug = Column(
        String,
        unique=True,
        index=True
    )
    content = Column(
        Text
    )
    author_id = Column(
        Integer,
        ForeignKey("users.id"),
        nullable=False
    )
    created_at = Column(
        DateTime,
        default=datetime.utcnow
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
    author = relationship(
        "UserModel",
        back_populates="blogs"
    )

    def __repr__(self):
        return f"<BlogModel(id={self.id}, title='{self.title}')>"



