from django.core.exceptions import ValidationError
from django.core.validators import validate_email


def validate_user_email(email):
    if email is None:
        raise ValidationError("Email is required")

    if not isinstance(email, str):
        raise ValidationError("Email must be a string")

    if not email:
        raise ValidationError("Email is required")

    try:
        validate_email(email)
    except ValidationError:
        raise ValidationError("Invalid email") from None

def validate_passwords(password, password_confirmation):
    if password is None or password_confirmation is None:
        raise ValidationError("Password and confirmation are required")

    if not isinstance(password, str):
        raise ValidationError("Password must be a string")

    if not isinstance(password_confirmation, str):
        raise ValidationError("Password confirmation must be a string")

    if not password or not password_confirmation:
        raise ValidationError("Password and confirmation are required")

    if any(char.isspace() for char in password) or any(
        char.isspace() for char in password_confirmation
    ):
        raise ValidationError("Password must not contain whitespace")

    if len(password) < 8 or len(password_confirmation) < 8:
        raise ValidationError("Password must be at least 8 characters long")
    if len(password) > 128 or len(password_confirmation) > 128:
        raise ValidationError("Password must not exceed 128 characters")

    if password != password_confirmation:
        raise ValidationError("Passwords do not match")