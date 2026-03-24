from datetime import datetime
from pydantic import BaseModel, EmailStr, Field
from typing import Optional

class BlogCreate(BaseModel):
    title: str = Field(
        ...,
        min_length=1,
        max_length=100,
    )
    content: str = Field(
        ...,
        min_length=1,
    )

class BlogOut(BaseModel):
    id: int
    title: str
    slug: str
    content: str
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True


class PaginationParams(BaseModel):

    skip : int = Field(
        0, 
        ge=0,
    )
    limit : int = Field(
        10, 
        ge=1, 
        le=100
    )

class PaginatedResponse(BaseModel):

    items: list
    total: int
    skip: int
    limit: int
    has_more: bool


class DeleteBlogResponse(BaseModel):

    message: str = Field(
        default="Blog deleted successfully"
    )

    deleted_blog : BlogOut


