from datetime import datetime
from pydantic import (
    BaseModel,
    EmailStr,   
    Field
)


"""
This module defines the Pydantic models for handling user-related data in the API.
The UserCreate model is used for validating the input data when creating a new user, ensuring thatthe email and password meet specified criteria.
The UserOut model is used for formatting the output data when returning user information, including fields such as id, email, role, created_at, and updated_at.
The TokenResponse model is used for formatting the output data when returning an access token upon successful login, including the access token, token type, user ID, email, and role.
"""


class UserCreate(BaseModel):
    email: EmailStr
    password: str = Field(
        ..., min_length=6
    )


class UserOut(BaseModel):
    id: int
    email: EmailStr
    role: str
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True


class TokenResponse(BaseModel):
    access_token: str
    token_type: str = Field(
        default="bearer"
    )    
    user_id:int
    email: EmailStr
    role: str    