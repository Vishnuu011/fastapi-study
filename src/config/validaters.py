import re
from src.excptions.custom_exceptions import ValidationException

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