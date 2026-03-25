from passlib.context import CryptContext
from passlib.exc import UnknownHashError
from jose import JWTError, jwt
from datetime import datetime, timedelta
from fastapi.security import OAuth2PasswordBearer
from src.config.config import settings

from src.excptions.custom_exceptions import AuthenticationException

pwd_context = CryptContext(
    schemes=["argon2"],
    deprecated="auto"
)

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="login")

def hash_password(password: str) -> str:
    return pwd_context.hash(password)
 

def verify_password(plain_password: str, hashed_password: str) -> bool:

    try:
        return pwd_context.verify(
            plain_password, 
            hashed_password
        )
    except UnknownHashError:
        return False
    

def create_access_token(data: dict, expires_delta: timedelta = None) -> str:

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