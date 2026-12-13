from django.contrib.auth.models import AbstractUser


class User(AbstractUser):
    """
    Custom user model for MehTech.
    Authentication is based on username and password.
    """

    pass
