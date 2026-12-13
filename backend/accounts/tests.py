
import json

from django.contrib.auth import get_user_model
from django.test import TestCase
        
User = get_user_model()

class HelloApiTests(TestCase):
    def test_invalid_json(self):
        response = self.client.post(
            "/api/hello/",
            data='{"username": ',
            content_type="application/json",
        )

        self.assertEqual(response.status_code, 400)
        self.assertEqual(
            response.json()["error"],
            "Invalid JSON",
        )


    def test_json_body_must_be_object(self):
        payload = [
            "nima",
            "StrongPassword123",
        ]

        response = self.client.post(
            "/api/hello/",
            data=json.dumps(payload),
            content_type="application/json",
        )

        self.assertEqual(response.status_code, 400)
        self.assertEqual(
            response.json()["error"],
            "JSON body must be an object",
        )

    def test_valid_request(self):
        payload = {
            "username": "nima",
            "password": "StrongPassword123",
            "password_confirmation": "StrongPassword123",
        }

        response = self.client.post(
            "/api/hello/",
            data=json.dumps(payload),
            content_type="application/json",
        )

        self.assertEqual(response.status_code, 200)
        self.assertEqual(
            response.json()["message"],
            "Validation successful",
        )
        self.assertEqual(
            response.json()["username"],
            "nima",
        )

    def test_missing_username(self):
        payload = {
            "password": "StrongPassword123",
            "password_confirmation": "StrongPassword123",
        }

        response = self.client.post(
            "/api/hello/",
            data=json.dumps(payload),
            content_type="application/json",
        )

        self.assertEqual(response.status_code, 400)
        self.assertEqual(
            response.json()["error"],
            "Username is required",
        )


    def test_invalid_username(self):
        payload = {
            "username": "not valid",
            "password": "StrongPassword123",
            "password_confirmation": "StrongPassword123",
        }

        response = self.client.post(
            "/api/hello/",
            data=json.dumps(payload),
            content_type="application/json",
        )

        self.assertEqual(response.status_code, 400)
        self.assertEqual(
            response.json()["error"],
            "Username must not contain whitespace",
        )

    def test_username_must_be_string(self):
        payload = {
            "username": 123,
            "password": "StrongPassword123",
            "password_confirmation": "StrongPassword123",
        }

        response = self.client.post(
            "/api/hello/",
            data=json.dumps(payload),
            content_type="application/json",
        )

        self.assertEqual(response.status_code, 400)
        self.assertEqual(
            response.json()["error"],
            "Username must be a string",
        )

    def test_password_must_be_string(self):
        payload = {
            "username": "nima",
            "password": 123,
            "password_confirmation": "StrongPassword123",
        }

        response = self.client.post(
            "/api/hello/",
            data=json.dumps(payload),
            content_type="application/json",
        )

        self.assertEqual(response.status_code, 400)
        self.assertEqual(
            response.json()["error"],
            "Password must be a string",
        )

    def test_password_confirmation_must_be_string(self):
        payload = {
            "username": "nima",
            "password": "StrongPassword123",
            "password_confirmation": 123,
        }

        response = self.client.post(
            "/api/hello/",
            data=json.dumps(payload),
            content_type="application/json",
        )

        self.assertEqual(response.status_code, 400)
        self.assertEqual(
            response.json()["error"],
            "Password confirmation must be a string",
        )

    def test_passwords_do_not_match(self):
        payload = {
            "username": "nima",
            "password": "StrongPassword123",
            "password_confirmation": "DifferentPassword123",
        }

        response = self.client.post(
            "/api/hello/",
            data=json.dumps(payload),
            content_type="application/json",
        )

        self.assertEqual(response.status_code, 400)
        self.assertEqual(
            response.json()["error"],
            "Passwords do not match",
        )

    def test_password_is_required(self):
        payload = {
            "username": "nima",
            "password": "",
            "password_confirmation": "StrongPassword123",
        }

        response = self.client.post(
            "/api/hello/",
            data=json.dumps(payload),
            content_type="application/json",
        )

        self.assertEqual(response.status_code, 400)
        self.assertEqual(
            response.json()["error"],
            "Password and confirmation are required",
        )

    def test_password_confirmation_is_required(self):
        payload = {
            "username": "nima",
            "password": "StrongPassword123",
            "password_confirmation": "",
        }

        response = self.client.post(
            "/api/hello/",
            data=json.dumps(payload),
            content_type="application/json",
        )

        self.assertEqual(response.status_code, 400)
        self.assertEqual(
            response.json()["error"],
            "Password and confirmation are required",
        )

    def test_password_null_is_invalid(self):
        payload = {
            "username": "nima",
            "password": None,
            "password_confirmation": "StrongPassword123",
        }

        response = self.client.post(
            "/api/hello/",
            data=json.dumps(payload),
            content_type="application/json",
        )

        self.assertEqual(response.status_code, 400)
        self.assertEqual(
            response.json()["error"],
            "Password and confirmation are required",
        )

    def test_both_passwords_are_empty(self):
        payload = {
            "username": "nima",
            "password": "",
            "password_confirmation": "",
        }

        response = self.client.post(
            "/api/hello/",
            data=json.dumps(payload),
            content_type="application/json",
        )

        self.assertEqual(response.status_code, 400)
        self.assertEqual(
            response.json()["error"],
            "Password and confirmation are required",
        )

    def test_get_method_not_allowed(self):
        response = self.client.get("/api/hello/")

        self.assertEqual(response.status_code, 405)
        self.assertEqual(
            response.json()["error"],
            "Method not allowed",
        )

    def test_put_method_not_allowed(self):
        response = self.client.put("/api/hello/")

        self.assertEqual(response.status_code, 405)
        self.assertEqual(
            response.json()["error"],
            "Method not allowed",
        )

    def test_delete_method_not_allowed(self):
        response = self.client.delete("/api/hello/")

        self.assertEqual(response.status_code, 405)
        self.assertEqual(
            response.json()["error"],
            "Method not allowed",
        )

    def test_patch_method_not_allowed(self):
        response = self.client.patch("/api/hello/")

        self.assertEqual(response.status_code, 405)
        self.assertEqual(
            response.json()["error"],
            "Method not allowed",
        )

    def test_missing_password(self):
        payload = {
            "username": "nima",
            "password_confirmation": "StrongPassword123",
        }

        response = self.client.post(
            "/api/hello/",
            data=json.dumps(payload),
            content_type="application/json",
        )

        self.assertEqual(response.status_code, 400)
        self.assertEqual(
            response.json()["error"],
            "Password and confirmation are required",
        )

    def test_missing_password_confirmation(self):
        payload = {
            "username": "nima",
            "password": "StrongPassword123",
        }

        response = self.client.post(
            "/api/hello/",
            data=json.dumps(payload),
            content_type="application/json",
        )

        self.assertEqual(response.status_code, 400)
        self.assertEqual(
            response.json()["error"],
            "Password and confirmation are required",
        )
    def test_password_with_whitespace_is_invalid(self):
        payload = {
            "username": "nima",
            "password": "Strong\tPassword123",
            "password_confirmation": "Strong\tPassword123",
        }

        response = self.client.post(
            "/api/hello/",
            data=json.dumps(payload),
            content_type="application/json",
        )

        self.assertEqual(response.status_code, 400)
        self.assertEqual(
            response.json()["error"],
            "Password must not contain whitespace",
        )

    def test_password_with_newline_is_invalid(self):
        payload = {
            "username": "nima",
            "password": "Strong\nPassword123",
            "password_confirmation": "Strong\nPassword123",
        }

        response = self.client.post(
            "/api/hello/",
            data=json.dumps(payload),
            content_type="application/json",
        )

        self.assertEqual(response.status_code, 400)
        self.assertEqual(
            response.json()["error"],
            "Password must not contain whitespace",
        )

    def test_password_with_7_characters_is_invalid(self):
        payload = {
            "username": "nima",
            "password": "Abc1234",
            "password_confirmation": "Abc1234",
        }

        response = self.client.post(
            "/api/hello/",
            data=json.dumps(payload),
            content_type="application/json",
        )

        self.assertEqual(response.status_code, 400)
        self.assertEqual(
            response.json()["error"],
            "Password must be at least 8 characters long",
        )

    def test_password_with_8_characters_is_valid(self):
        payload = {
            "username": "nima",
            "password": "Abc12345",
            "password_confirmation": "Abc12345",
        }

        response = self.client.post(
            "/api/hello/",
            data=json.dumps(payload),
            content_type="application/json",
        )

        self.assertEqual(response.status_code, 200)
        self.assertEqual(
            response.json()["message"],
            "Validation successful",
        )

    def test_password_with_129_characters_is_invalid(self):
        password = "A" * 129

        payload = {
            "username": "nima",
            "password": password,
            "password_confirmation": password,
        }

        response = self.client.post(
            "/api/hello/",
            data=json.dumps(payload),
            content_type="application/json",
        )

        self.assertEqual(response.status_code, 400)
        self.assertEqual(
            response.json()["error"],
            "Password must not exceed 128 characters",
        )

    def test_password_with_128_characters_is_valid(self):
        password = "A" * 128

        payload = {
            "username": "nima",
            "password": password,
            "password_confirmation": password,
        }

        response = self.client.post(
            "/api/hello/",
            data=json.dumps(payload),
            content_type="application/json",
        )

        self.assertEqual(response.status_code, 200)
        self.assertEqual(
            response.json()["message"],
            "Validation successful",
        )
        
class CustomUserModelTests(TestCase):

    def test_create_user(self):
        user = User.objects.create_user(
            username="nima",
            password="StrongPassword123",
        )

        self.assertEqual(user.username, "nima")
        self.assertTrue(user.check_password("StrongPassword123"))

    def test_password_is_hashed(self):
        user = User.objects.create_user(
            username="nima",
            password="StrongPassword123",
        )

        self.assertNotEqual(user.password, "StrongPassword123")

    def test_check_password_with_invalid_password(self):
        user = User.objects.create_user(
            username="nima",
            password="StrongPassword123",
        )

        self.assertFalse(user.check_password("WrongPassword123"))