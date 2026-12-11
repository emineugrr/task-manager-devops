from werkzeug.exceptions import InternalServerError
import pytest
from app import app, tasks


@pytest.fixture
def client():
    tasks.clear()

    with app.test_client() as client:
        yield client

    tasks.clear()


def test_home(client):
    response = client.get("/")

    assert response.status_code == 200


def test_health(client):
    response = client.get("/health")

    assert response.status_code == 200
    assert response.get_json()["status"] == "healthy"


def test_get_tasks(client):
    response = client.get("/tasks")

    assert response.status_code == 200
    assert response.get_json() == []


def test_add_task(client):
    response = client.post(
        "/tasks",
        json={"title": "Test Task"}
    )

    assert response.status_code == 201
    assert response.get_json()["title"] == "Test Task"


def test_invalid_task(client):
    response = client.post(
        "/tasks",
        json={"title": ""}
    )

    assert response.status_code == 400


def test_internal_error(client):
    with app.test_request_context("/"):
        response, status = app.handle_http_exception(
            InternalServerError()
        )

    assert status == 500
    assert response.get_json()["error"] == "Internal server error"
