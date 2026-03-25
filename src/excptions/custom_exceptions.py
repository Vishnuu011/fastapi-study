from pydantic import BaseModel
from fastapi import HTTPException
from typing import Optional

class ErrorResponse(BaseModel):

    error_type : str
    message: str
    details: Optional[str] = None



class AppHTTPException(HTTPException):

    def __init__(
            self, 
            status_code: int, 
            error_type: str, 
            message: str, 
            details: str = None
    ):
        self.status_code = status_code
        self.error_response = ErrorResponse(
            error_type=error_type,
            message=message,
            details=details
        )
        super().__init__(
            status_code=status_code, 
            detail=self.error_response.dict()
        )   



class ValidationException(AppHTTPException):

    def __init__(self, message: str="Validation Error", details: list | str = None):
        super().__init__(
            status_code=422, 
            error_type="Validation Error", 
            message=message, 
            details=details
        )



class AuthenticationException(AppHTTPException):

    def __init__(self, message: str="Authentication Error", details: dict = None):
        super().__init__(
            status_code=401, 
            error_type="Authentication Error", 
            message=message, 
            details=details
        )



class AuthorizationException(AppHTTPException):

    def __init__(self, message: str="Authorization Error", details: dict = None):
        super().__init__(
            status_code=403, 
            error_type="Authorization Error", 
            message=message, 
            details=details
        )  

class NotFoundException(AppHTTPException):
    
    def __init__(self, message: str="Not Found Error", details: dict = None):
        super().__init__(
            status_code=404, 
            error_type="Not Found Error", 
            message=message, 
            details=details
        )   

class conflictException(AppHTTPException):

    def __init__(self, message: str="Conflict Error", details: dict = None):
        super().__init__(
            status_code=409, 
            error_type="Conflict Error", 
            message=message, 
            details=details
        )                   