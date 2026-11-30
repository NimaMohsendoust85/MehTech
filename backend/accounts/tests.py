
import json

from django.test import TestCase


class HelloApiTests(TestCase):
    def test_invalid_json(self):
        response = self.client.post(
            "/api/hello/",
            data='{"email": ',
            content_type="application/json",
        )

        self.assertEqual(response.status_code, 400)
        self.assertEqual(
            response.json()["error"],
            "Invalid JSON",
        )


    def test_json_body_must_be_object(self):
        payload = [
            "user@example.com",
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
            "email": "user@example.com",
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
            response.json()["email"],
            "user@example.com",
        )

    def test_missing_email(self):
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
            "Email is required",
        )


    def test_invalid_email(self):
        payload = {
            "email": "not-an-email",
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
            "Invalid email",
        )

    def test_email_must_be_string(self):
        payload = {
            "email": 123,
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
            "Email must be a string",
        )

    def test_password_must_be_string(self):
        payload = {
            "email": "user@example.com",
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
            "email": "user@example.com",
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
            "email": "user@example.com",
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
            "email": "user@example.com",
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
            "email": "user@example.com",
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
            "email": "user@example.com",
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
            "email": "user@example.com",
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
            "email": "user@example.com",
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
            "email": "user@example.com",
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
            "email": "user@example.com",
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
            "email": "user@example.com",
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
            "email": "user@example.com",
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
            "email": "user@example.com",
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
            "email": "user@example.com",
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
            "email": "user@example.com",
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