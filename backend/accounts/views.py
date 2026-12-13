import json

from django.core.exceptions import ValidationError
from django.http import JsonResponse

from accounts.validators import validate_passwords, validate_username


def hello(request):
    if request.method != "POST":
        return JsonResponse(
            {"error": "Method not allowed"},
            status=405
        )

    try:
        data = json.loads(request.body)
    except (json.JSONDecodeError, UnicodeDecodeError):
        return JsonResponse(
            {"error": "Invalid JSON"},
            status=400
        )

    if not isinstance(data, dict):
        return JsonResponse(
            {"error": "JSON body must be an object"},
            status=400
        )

    username = data.get("username")
    password = data.get("password")
    password_confirmation = data.get("password_confirmation")

    try:
        validate_username(username)
        validate_passwords(password, password_confirmation)
    except ValidationError as error:
        return JsonResponse(
            {"error": error.messages[0]},
            status=400
        )

    return JsonResponse({
        "message": "Validation successful",
        "username": username
    })