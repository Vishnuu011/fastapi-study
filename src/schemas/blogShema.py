from datetime import datetime
from pydantic import BaseModel, EmailStr, Field
from typing import Optional


"""
This module defines the Pydantic models for handling blog-related data in the API.
The BlogCreate model is used for validating the input data when creating a new blog post, ensuring that the title and content meet specified criteria.
The BlogOut model is used for formatting the output data when returning blog post information, including fields such as id, title, slug, content, created_at, and updated_at.
The PaginationParams model is used for validating pagination parameters when retrieving lists of blog posts, ensuring that the skip and limit values are within acceptable ranges.
The PaginatedResponse model is used for formatting the output data when returning paginated lists of blog posts, including the total number of items, the list of items, and pagination metadata.
The DeleteBlogResponse model is used for formatting the output data when a blog post is deleted, providing a success message and the details of the deleted blog post.
"""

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


