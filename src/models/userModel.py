from sqlalchemy import (
    Column, 
    Integer,
    String, 
    DateTime
)

from sqlalchemy.orm import relationship
from datetime import datetime
from src.database.base import Base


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




    