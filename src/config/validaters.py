import re
from src.excptions.custom_exceptions import ValidationException


"""
This module contains validation classes for validating user input such as passwords and email addresses.
The PasswordValidator class provides a method to validate password strength based on criteria such as length, 
presence of uppercase and lowercase letters, digits, and special characters.
The EmailValidator class provides a method to validate the format of email addresses using a regular expression.
"""

class PasswordValidator:

    @staticmethod
    def validate(password: str) -> None:

        if len(password) < 8:
            raise ValidationException(
                
                details="Password must be at least 8 characters long"
            )
        
        if not re.search(r"[A-Z]", password):
            raise ValidationException(
                details="Password must contain at least one uppercase letter"
            )
        if not re.search(r"[a-z]", password):
            raise ValidationException(
                details="Password must contain at least one lowercase letter"
            )
        if not re.search(r"[0-9]", password):
            raise ValidationException(
                details="Password must contain at least one digit"
            )
        if not re.search(r"[!@#$%^&*(),.?\":{}|<>]", password):
            raise ValidationException(
                details="Password must contain at least one special character"
            )
        


class EmailValidator:

    @staticmethod
    def validate(email: str) -> None:

        email_regex = r"^[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+$"
        if not re.match(email_regex, email):
            raise ValidationException(
                details="Invalid email format"
            )        
        

class StringValidator:

    @staticmethod
    def validate_length(value: str, min_length: int = 1, max_length: int = 255) -> None:

        if len(value) < min_length:
            raise ValidationException(
                
                details=f"String must be at least {min_length} characters long"
            )
        if len(value) > max_length:
            raise ValidationException(
                details=f"String must be at most {max_length} characters long"
            )