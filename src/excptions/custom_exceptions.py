from pydantic import BaseModel
from fastapi import HTTPException
from typing import Optional


""""
Custom exceptions for the application, including validation, authentication, authorization, not found, and conflict errors. 
Each exception class inherits from a base AppHTTPException that formats the error response consistently.

"""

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
        self.error_type = error_type
        self.message = message
        self.details = details
        self.error_response = ErrorResponse(
            error_type=self.error_type,
            message=self.message,
            details=self.details
        )
        super().__init__(
            status_code=self.status_code, 
            detail=self.error_response.dict()
        )   



class ValidationException(AppHTTPException):

    def __init__(self, message: str="Validation Error", details: Optional[str] = None):
        super().__init__(
            status_code=422, 
            error_type="Validation Error", 
            message=message, 
            details=details
        )



class AuthenticationException(AppHTTPException):

    def __init__(self, message: str="Authentication Error", details: Optional[str] = None):
        super().__init__(
            status_code=401, 
            error_type="Authentication Error", 
            message=message, 
            details=details
        )



class AuthorizationException(AppHTTPException):

    def __init__(self, message: str="Authorization Error", details: Optional[str] = None):
        super().__init__(
            status_code=403, 
            error_type="Authorization Error", 
            message=message, 
            details=details
        )  

class NotFoundException(AppHTTPException):
    
    def __init__(self, message: str="Not Found Error", details: Optional[str] = None):
        super().__init__(
            status_code=404, 
            error_type="Not Found Error", 
            message=message, 
            details=details
        )   

class conflictException(AppHTTPException):

    def __init__(self, message: str="Conflict Error", details: Optional[str] = None):
        super().__init__(
            status_code=409, 
            error_type="Conflict Error", 
            message=message, 
            details=details
        )                   
        