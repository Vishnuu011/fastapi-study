from passlib.context import CryptContext
from passlib.exc import UnknownHashError
from jose import JWTError, jwt
from datetime import datetime, timedelta
from fastapi.security import OAuth2PasswordBearer
from src.config.config import settings

from src.excptions.custom_exceptions import AuthenticationException


## Security helper functions for password hashing, token creation, and verification.
pwd_context = CryptContext(
    schemes=["argon2"],
    deprecated="auto"
)

## Security helper functions for password hashing, token creation, and verification.
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="login")

def hash_password(password: str) -> str:
    """
    Hash a password using the configured hashing algorithm.
    Args:
        password (str): The plain text password to hash.
    Returns:
        str: The hashed password.

    """
    return pwd_context.hash(password)
 

def verify_password(plain_password: str, hashed_password: str) -> bool:

    """
    Verify a plain text password against a hashed password.
    Args:
        plain_password (str): The plain text password to verify.
        hashed_password (str): The hashed password to compare against.
    Returns:
        bool: True if the passwords match, False otherwise.
    """

    try:
        return pwd_context.verify(
            plain_password, 
            hashed_password
        )
    except UnknownHashError:
        return False
    

def create_access_token(data: dict, expires_delta: timedelta = None) -> str:

    """
    Create an access token with the given data and expiration delta.
    Args:
        data (dict): The data to include in the token.
        expires_delta (timedelta): The expiration delta for the token.
    Returns:
        str: The encoded access token.
    """

    try:
        to_encode = data.copy()
        expire = datetime.utcnow() + (expires_delta or timedelta(minutes=15))
        to_encode.update({"exp": expire})
        encoded_jwt = jwt.encode(
            to_encode, 
            settings.SECRET_KEY, 
            algorithm=settings.ALGORITHM
        )
        return encoded_jwt
    except Exception as e:
        raise AuthenticationException(
            detail="Failed to create access token"
        ) from e
    

def decode_access_token(token: str) -> dict:

    """
    Decode an access token and return its payload.
    Args:
        token (str): The access token to decode.
    Returns:
        dict: The decoded token payload.
    """

    try:
        payload = jwt.decode(
            token, 
            settings.SECRET_KEY, 
            algorithms=[settings.ALGORITHM]
        )
        return payload
    except JWTError as e:
        raise AuthenticationException(
            detail="Invalid access token"
        ) from e