import main
from fastapi.testclient import TestClient
from main import app, tasks, task_id_counter

client = TestClient(app)


def setup_function():
    main.tasks.clear()
    main.task_id_counter = 1



def test_create_task():
    response = client.post("/tasks", json={
        "title": "Test task",
        "description": "Some text",
        "done": False
    })
    assert response.status_code == 201
    data = response.json()
    assert data["title"] == "Test task"
    assert data["id"] == 1


def test_get_tasks():
    client.post("/tasks", json={"title": "Task 1"})
    client.post("/tasks", json={"title": "Task 2"})

    response = client.get("/tasks")
    assert response.status_code == 200
    assert len(response.json()) == 2


def test_update_task():
    client.post("/tasks", json={"title": "Old title"})
    response = client.put("/tasks/1", json={"title": "New title", "done": True})
    assert response.status_code == 200
    assert response.json()["title"] == "New title"


def test_update_nonexistent_task():
    response = client.put("/tasks/999", json={"title": "X"})
    assert response.status_code == 404


def test_delete_task():
    client.post("/tasks", json={"title": "Task"})
    response = client.delete("/tasks/1")
    assert response.status_code == 204
    assert len(tasks) == 0


def test_delete_nonexistent_task():
    response = client.delete("/tasks/999")
    assert response.status_code == 404