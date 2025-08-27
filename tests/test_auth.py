import pytest
from fastapi.testclient import TestClient

def test_register_user(client: TestClient):
    response = client.post(
        "/api/v1/auth/register",
        json={
            "email": "newuser@example.com",
            "username": "newuser",
            "first_name": "New",
            "last_name": "User",
            "password": "NewPass123!"
        }
    )
    assert response.status_code == 201
    data = response.json()
    assert data["email"] == "newuser@example.com"
    assert data["username"] == "newuser"
    assert "hashed_password" not in data

def test_register_duplicate_email(client: TestClient, test_user):
    response = client.post(
        "/api/v1/auth/register",
        json={
            "email": test_user.email,
            "username": "different",
            "first_name": "Different",
            "last_name": "User",
            "password": "DiffPass123!"
        }
    )
    assert response.status_code == 400
    assert "Email already registered" in response.json()["detail"]

def test_register_invalid_password(client: TestClient):
    response = client.post(
        "/api/v1/auth/register",
        json={
            "email": "weak@example.com",
            "username": "weak",
            "first_name": "Weak",
            "last_name": "User",
            "password": "weak"
        }
    )
    assert response.status_code == 422

def test_login_success(client: TestClient, test_user):
    response = client.post(
        "/api/v1/auth/login",
        data={"username": test_user.email, "password": "TestPass123!"}
    )
    assert response.status_code == 200
    data = response.json()
    assert "access_token" in data
    assert "refresh_token" in data
    assert data["token_type"] == "bearer"

def test_login_wrong_credentials(client: TestClient, test_user):
    response = client.post(
        "/api/v1/auth/login",
        data={"username": test_user.email, "password": "wrongpassword"}
    )
    assert response.status_code == 401
    assert "Incorrect email or password" in response.json()["detail"]

def test_password_reset_request(client: TestClient, test_user):
    response = client.post(
        "/api/v1/auth/password-reset",
        json={"email": test_user.email}
    )
    assert response.status_code == 200
    assert "password reset link has been sent" in response.json()["message"]

def test_password_reset_nonexistent_email(client: TestClient):
    response = client.post(
        "/api/v1/auth/password-reset",
        json={"email": "nonexistent@example.com"}
    )
    assert response.status_code == 200
    assert "password reset link has been sent" in response.json()["message"]