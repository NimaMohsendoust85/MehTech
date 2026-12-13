from django.core.exceptions import ValidationError


def validate_username(username):
    if username is None or username == "":
        raise ValidationError("Username is required")

    if not isinstance(username, str):
        raise ValidationError("Username must be a string")

    if any(char.isspace() for char in username):
        raise ValidationError("Username must not contain whitespace")

    if len(username) > 150:
        raise ValidationError("Username must not exceed 150 characters")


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