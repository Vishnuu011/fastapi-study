from fastapi import Depends
from sqlalchemy.orm import Session
from jose import JWTError
from src.helpers.security import create_access_token, oauth2_scheme
from src.database.sessionmaker import SessionLocal
from src.models.userModel import UserModel
from src.excptions.custom_exceptions import AuthenticationException
from src.logger.custom_logger import logger
from src.config.config import settings
from jose import jwt


def get_db():

    """
    Get a database session.
    Returns:
        Session: A database session.

    """

    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


def get_current_user(
        token: str = Depends(oauth2_scheme),
        db: Session = Depends(get_db)
) -> UserModel:
    
    """
    Get the current authenticated user based on the provided token.
    Args:
        token (str): The authentication token.
        db (Session): The database session.
    Returns:
        UserModel: The authenticated user.
    """

    try:
        payload = jwt.decode(
            token,
            settings.SECRET_KEY,
            algorithms=[settings.ALGORITHM]
        )

        email = payload.get("sub")

        if email is None:
            raise AuthenticationException(
                details="Invalid authentication credentials"
            )

    except JWTError:
        raise AuthenticationException(
            details="Could not validate credentials"
        )

    user = db.query(UserModel).filter(
        UserModel.email == email
    ).first()

    if not user:
        raise AuthenticationException(
            details="User not found"
        )

    return user