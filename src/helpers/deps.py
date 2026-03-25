from fastapi import Depends
from sqlalchemy.orm import Session
from jose import JWTError
from src.helpers.security import oauth2_scheme, decode_access_token
from src.database.sessionmaker import SessionLocal
from src.models.userModel import UserModel
from src.excptions.custom_exceptions import AuthenticationException
from src.logger.custom_logger import logger

def get_db():

    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


def get_current_user(
        token: str = Depends(oauth2_scheme),
        db: Session = Depends(get_db)
) -> UserModel:

    try:
        payload = decode_access_token(token)
        user_id: int = payload.get("sub")
        if user_id is None:
            raise AuthenticationException(
                detail="Invalid authentication credentials"
            )
    except JWTError as e:
        logger.error(f"JWT decoding error: {e}")
        raise AuthenticationException(
            detail="Could not validate credentials"
        ) from e  

    user = db.query(
        UserModel
    ).filter(
        UserModel.id == user_id
    ).first() 
    if user is None:
        raise AuthenticationException(
            detail="User not found"
        )
    logger.info(
        f"Authenticated user: {user.username} (ID: {user.id})"
    )    
    return user 