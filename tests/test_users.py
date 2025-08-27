import pytest
from fastapi.testclient import TestClient

def test_get_current_user(client: TestClient, user_token: str, test_user):
    response = client.get(
        "/api/v1/users/me",
        headers={"Authorization": f"Bearer {user_token}"}
    )
    assert response.status_code == 200
    data = response.json()
    assert data["email"] == test_user.email
    assert data["username"] == test_user.username

def test_get_current_user_unauthorized(client: TestClient):
    response = client.get("/api/v1/users/me")
    assert response.status_code == 401

def test_update_current_user(client: TestClient, user_token: str):
    response = client.put(
        "/api/v1/users/me",
        headers={"Authorization": f"Bearer {user_token}"},
        json={"first_name": "Updated"}
    )
    assert response.status_code == 200
    data = response.json()
    assert data["first_name"] == "Updated"

def test_get_users_admin_only(client: TestClient, user_token: str):
    response = client.get(
        "/api/v1/users/",
        headers={"Authorization": f"Bearer {user_token}"}
    )
    assert response.status_code == 403

def test_get_users_as_admin(client: TestClient, admin_token: str):
    response = client.get(
        "/api/v1/users/",
        headers={"Authorization": f"Bearer {admin_token}"}
    )
    assert response.status_code == 200
    data = response.json()
    assert isinstance(data, list)

def test_get_user_by_id_as_admin(client: TestClient, admin_token: str, test_user):
    response = client.get(
        f"/api/v1/users/{test_user.id}",
        headers={"Authorization": f"Bearer {admin_token}"}
    )
    assert response.status_code == 200
    data = response.json()
    assert data["id"] == test_user.id

def test_update_user_as_admin(client: TestClient, admin_token: str, test_user):
    response = client.put(
        f"/api/v1/users/{test_user.id}",
        headers={"Authorization": f"Bearer {admin_token}"},
        json={"first_name": "AdminUpdated"}
    )
    assert response.status_code == 200
    data = response.json()
    assert data["first_name"] == "AdminUpdated"

def test_delete_user_as_admin(client: TestClient, admin_token: str, test_user):
    response = client.delete(
        f"/api/v1/users/{test_user.id}",
        headers={"Authorization": f"Bearer {admin_token}"}
    )
    assert response.status_code == 200