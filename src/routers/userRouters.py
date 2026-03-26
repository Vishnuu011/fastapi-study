from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError
from src.schemas.blogShema import BlogOut
from src.schemas.userShema import UserCreate, UserOut, TokenResponse
from src.models.userModel import UserModel
from src.helpers.deps import get_db
from src.helpers.security import create_access_token, verify_password, hash_password
from src.logger.custom_logger import logger
from src.excptions.custom_exceptions import ValidationException, AuthenticationException, conflictException
from src.config.validaters import PasswordValidator, EmailValidator


router = APIRouter(
    prefix="/api/v1/users",
    tags=["Authentication"]
)


@router.post("/register", response_model=UserOut, status_code=status.HTTP_201_CREATED)
def register_user(user_in: UserCreate, db: Session = Depends(get_db)):
   
   """"
    User registration endpoint. Validates input, 
    checks for existing user, 
    and creates a new user in the database.
    Args:
        user_in (UserCreate): User registration data.
        db (Session): Database session.
    Returns:
        UserOut: Registered user data.    
   """

   EmailValidator.validate(user_in.email)
   PasswordValidator.validate(user_in.password)
    
   logger.info(f"Attempting to register user with email: {user_in.email}")

   existing_user = db.query(
     UserModel
   ).filter(UserModel.email == user_in.email).first()
   if existing_user:
       logger.warning(
           f"User with email {user_in.email} already exists"
       )
       raise conflictException(
           "User with this email already exists"
       )

   try:
       user = UserModel(
           email=user_in.email,
           password_hash=hash_password(
               user_in.password
           )
       )

       db.add(user)
       db.commit()
       db.refresh(user)
       logger.info(
           f"User registered successfully: {user.email} (ID: {user.id})"
       )
       return user
   except IntegrityError as e:
       logger.error(f"Database integrity error during registration: {e}")
       db.rollback()
       raise ValidationException("Failed to register user due to database error") from e
   


@router.post("/login", response_model=TokenResponse)
def login_user(user_in: UserCreate, db: Session = Depends(get_db)):

    """
    User login endpoint. Validates credentials 
    and generates an access token.
    
    Args:
        user_in (UserCreate): User login data.
        db (Session): Database session.
    Returns:
        TokenResponse: Access token and user information.
    """

    logger.info(
        f"Attempting to log in user with email: {user_in.email}"
    )

    user = db.query(
        UserModel
    ).filter(
        UserModel.email == user_in.email
    ).first()
    if not user:
        logger.warning(
            f"Login failed: User with email {user_in.email} not found"
        )
        raise AuthenticationException("Invalid email or password")

    if not verify_password(user_in.password, user.password_hash):
        logger.warning(
            f"Login failed: Incorrect password for email {user_in.email}"
        )
        raise AuthenticationException("Invalid email or password")

    access_token = create_access_token(
        data={"user_id": str(user.id), "sub": str(user.email)}
    )
    logger.info(
        f"User logged in successfully: {user_in.email}"
    )
    return {
        "access_token": access_token,
        "token_type": "bearer", 
        "user_id": user.id,
        "email": user.email,    
        "role": user.role
    }

