from fastapi import APIRouter, Depends, status, Query
from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError
from typing import List
import re
from src.schemas.blogShema import (
    BlogCreate, 
    BlogOut, 
    PaginationParams, 
    PaginatedResponse, 
    DeleteBlogResponse
)
from src.models.blogModel import BlogModel
from src.helpers.deps import get_db, get_current_user
from src.logger.custom_logger import logger
from src.excptions.custom_exceptions import (
    ValidationException, 
    AuthenticationException, 
    conflictException
)
from src.config.validaters import PasswordValidator, EmailValidator


router = APIRouter(
    prefix="/api/v1/blogs",
    tags=["Blogs"]
)

def generate_slug(title: str) -> str:

    """
    Generate a URL-friendly slug from the blog title.
    Args:
    title (str): The title of the blog post.
    Returns:
    str: A slug generated from the title.
    """

    slug = re.sub(r'[^a-zA-Z0-9]+', '-', title.lower()).strip('-')
    return slug


@router.get("/blogs", response_model=PaginatedResponse)
def get_blogs(
    skip: int = Query(0, ge=0),
    limit: int = Query(10, ge=1, le=100),
    db: Session = Depends(get_db)
):
    
    """
    Retrieve a list of blog posts with pagination.
    Args:
        skip (int): Number of items to skip.
        limit (int): Maximum number of items to return.
        db (Session): Database session.
    Returns:
        PaginatedResponse: Paginated list of blog posts.
    """
    
    total = db.query(
        BlogModel
    ).count()
    blogs = db.query(
        BlogModel
    ).offset(skip).limit(limit).all()
    blog_items = [
        BlogOut.model_validate(blog) for blog in blogs
    ]
    return {
        "total": total,
        "items": blog_items,
        "skip": skip,
        "limit": limit,
        "has_more": (skip + limit) < total
    }

@router.post("/blogs", response_model=BlogOut, status_code=status.HTTP_201_CREATED)
def create_blog(
    blog_in: BlogCreate, 
    db: Session = Depends(get_db), 
    user=Depends(get_current_user)
) -> BlogModel:
    
    """
    Create a new blog post.
    Args:
        blog_in (BlogCreate): Blog creation data.
        db (Session): Database session.
        user (UserModel): Current authenticated user.
    Returns:
        BlogModel: Created blog post.
    """
    
    if not user:
        raise AuthenticationException(
            "Authentication required to create a blog"
        )
    
    slug = generate_slug(blog_in.title)

    new_blog = BlogModel(
        title=blog_in.title,
        content=blog_in.content,
        slug=slug,
        author_id=user.id
    )

    db.add(new_blog)
    try:
        db.commit()
        db.refresh(new_blog)
        logger.info(f"Blog created successfully: {new_blog.title} (ID: {new_blog.id}) by user {user.email}")
    except IntegrityError:
        db.rollback()
        logger.error(f"Blog creation failed due to slug conflict: {slug}")
        raise conflictException("Blog with this title already exists")

    return BlogOut.model_validate(new_blog)


@router.put("/blogs/{blog_id}", response_model=BlogOut)
def update_blog(
    blog_id: int, 
    blog_in: BlogCreate, 
    db: Session = Depends(get_db), 
    user=Depends(get_current_user)
) -> BlogModel:
    
    """
    Update an existing blog post.
    Args:
        blog_id (int): The ID of the blog post to update.
        blog_in (BlogCreate): Updated blog data.
        db (Session): Database session.
        user (UserModel): Current authenticated user.
    Returns:
        BlogModel: Updated blog post.

    """
    
    if not user:
        raise AuthenticationException(
            "Authentication required to update a blog"
        )
    
    updated_blog = db.query(
        BlogModel
    ).filter(
        BlogModel.id == blog_id
    ).first()
    
    if not updated_blog:
        raise ValidationException("Blog not found")
    
    if updated_blog.author_id != user.id:
        raise AuthenticationException(
            "You do not have permission to update this blog"
        )
    
    slug = generate_slug(blog_in.title)

    updated_blog.title = blog_in.title
    updated_blog.content = blog_in.content
    updated_blog.slug = slug

    try:
        db.commit()

        db.refresh(updated_blog)

        logger.info(
            f"Blog updated successfully: {updated_blog.title} (ID: {updated_blog.id}) by user {user.email}"
        )

    except IntegrityError:
        db.rollback()
        logger.error(
            f"Blog update failed due to slug conflict: {slug}"
        )
        raise conflictException(
            "Blog with this title already exists"
        )

    return BlogOut.model_validate(updated_blog)


@router.delete("/blogs/{blog_id}", response_model=DeleteBlogResponse)    
def delete_blog(
    blog_id: int, 
    db: Session = Depends(get_db), 
    user=Depends(get_current_user)
) -> DeleteBlogResponse:
    
    if not user:
        raise AuthenticationException(
            "Authentication required to delete a blog"
        )
    
    blog = db.query(BlogModel).filter(BlogModel.id == blog_id).first()
    
    if not blog:
        raise ValidationException(
            "Blog not found"
        )
    
    if blog.author_id != user.id:
        raise AuthenticationException(
            "You do not have permission to delete this blog"
        )
    
    db.delete(blog)
    db.commit()
    logger.info(
        f"Blog deleted successfully: {blog.title} (ID: {blog.id}) by user {user.email}"
    )
    
    return DeleteBlogResponse(
        message="Blog deleted successfully",
        blog_id=blog_id,
        deleted_blog=BlogOut.model_validate(blog)
    )

    




    
    
