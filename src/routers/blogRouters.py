from fastapi import APIRouter, Depends, status, Query
from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError
from typing import List
import re
from src.schemas.blogShema import BlogCreate, BlogOut, PaginationParams, PaginatedResponse, DeleteBlogResponse
from src.models.blogModel import BlogModel
from src.helpers.deps import get_db, get_current_user
from src.logger.custom_logger import logger
from src.excptions.custom_exceptions import ValidationException, AuthenticationException, conflictException
from src.config.validaters import PasswordValidator, EmailValidator


router = APIRouter(
    prefix="/api/v1/blogs",
    tags=["Blogs"]
)

def generate_slug(title: str) -> str:
    slug = re.sub(r'[^a-zA-Z0-9]+', '-', title.lower()).strip('-')
    return slug


@router.get("/blogs", response_model=PaginatedResponse)
def get_blogs(
    skip: int = Query(0, ge=0),
    limit: int = Query(10, ge=1, le=100),
    db: Session = Depends(get_db)
):
    
    total = db.query(BlogModel).count()
    blogs = db.query(BlogModel).offset(skip).limit(limit).all()
    blog_items = [BlogOut.model_validate(blog) for blog in blogs]
    return {
        "total": total,
        "items": blog_items,
        "skip": skip,
        "limit": limit,
        "has_next": (skip + limit) < total
    }