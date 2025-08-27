import pytest
from fastapi.testclient import TestClient
from app.models.todo import Todo

def test_create_todo(client: TestClient, user_token: str):
    response = client.post(
        "/api/v1/todos/",
        headers={"Authorization": f"Bearer {user_token}"},
        json={
            "title": "Test Todo",
            "description": "Test Description",
            "priority": "high"
        }
    )
    assert response.status_code == 201
    data = response.json()
    assert data["title"] == "Test Todo"
    assert data["description"] == "Test Description"
    assert data["priority"] == "high"
    assert data["completed"] == False

def test_get_todos(client: TestClient, user_token: str):
    client.post(
        "/api/v1/todos/",
        headers={"Authorization": f"Bearer {user_token}"},
        json={"title": "Todo 1"}
    )
    client.post(
        "/api/v1/todos/",
        headers={"Authorization": f"Bearer {user_token}"},
        json={"title": "Todo 2"}
    )
    
    response = client.get(
        "/api/v1/todos/",
        headers={"Authorization": f"Bearer {user_token}"}
    )
    assert response.status_code == 200
    data = response.json()
    assert len(data) >= 2

def test_get_todo_by_id(client: TestClient, user_token: str):
    create_response = client.post(
        "/api/v1/todos/",
        headers={"Authorization": f"Bearer {user_token}"},
        json={"title": "Specific Todo"}
    )
    todo_id = create_response.json()["id"]
    
    response = client.get(
        f"/api/v1/todos/{todo_id}",
        headers={"Authorization": f"Bearer {user_token}"}
    )
    assert response.status_code == 200
    data = response.json()
    assert data["title"] == "Specific Todo"

def test_update_todo(client: TestClient, user_token: str):
    create_response = client.post(
        "/api/v1/todos/",
        headers={"Authorization": f"Bearer {user_token}"},
        json={"title": "Original Title"}
    )
    todo_id = create_response.json()["id"]
    
    response = client.put(
        f"/api/v1/todos/{todo_id}",
        headers={"Authorization": f"Bearer {user_token}"},
        json={"title": "Updated Title", "completed": True}
    )
    assert response.status_code == 200
    data = response.json()
    assert data["title"] == "Updated Title"
    assert data["completed"] == True

def test_delete_todo(client: TestClient, user_token: str):
    create_response = client.post(
        "/api/v1/todos/",
        headers={"Authorization": f"Bearer {user_token}"},
        json={"title": "To Delete"}
    )
    todo_id = create_response.json()["id"]
    
    response = client.delete(
        f"/api/v1/todos/{todo_id}",
        headers={"Authorization": f"Bearer {user_token}"}
    )
    assert response.status_code == 200
    
    get_response = client.get(
        f"/api/v1/todos/{todo_id}",
        headers={"Authorization": f"Bearer {user_token}"}
    )
    assert get_response.status_code == 404

def test_get_completed_todos(client: TestClient, user_token: str):
    client.post(
        "/api/v1/todos/",
        headers={"Authorization": f"Bearer {user_token}"},
        json={"title": "Completed Todo", "completed": True}
    )
    
    response = client.get(
        "/api/v1/todos/?completed=true",
        headers={"Authorization": f"Bearer {user_token}"}
    )
    assert response.status_code == 200

def test_unauthorized_todo_access(client: TestClient):
    response = client.get("/api/v1/todos/")
    assert response.status_code == 401