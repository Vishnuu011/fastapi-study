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



