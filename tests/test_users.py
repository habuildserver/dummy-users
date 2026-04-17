import pytest
from fastapi.testclient import TestClient

from app.main import app
from app import db

client = TestClient(app)


@pytest.fixture(autouse=True)
def clear_db():
    db.clear()
    yield
    db.clear()


def test_health():
    res = client.get("/health")
    assert res.status_code == 200
    assert res.json() == {"status": "ok"}


def test_create_user():
    res = client.post("/users", json={"name": "Alice", "email": "alice@example.com"})
    assert res.status_code == 201
    body = res.json()
    assert body["name"] == "Alice"
    assert body["email"] == "alice@example.com"
    assert "id" in body
    assert "created_at" in body


def test_list_users():
    client.post("/users", json={"name": "Alice", "email": "alice@example.com"})
    client.post("/users", json={"name": "Bob", "email": "bob@example.com"})
    res = client.get("/users")
    assert res.status_code == 200
    assert len(res.json()) == 2


def test_get_user():
    create_res = client.post("/users", json={"name": "Carol", "email": "carol@example.com"})
    user_id = create_res.json()["id"]
    res = client.get(f"/users/{user_id}")
    assert res.status_code == 200
    assert res.json()["name"] == "Carol"


def test_get_user_not_found():
    res = client.get("/users/nonexistent")
    assert res.status_code == 404


def test_delete_user():
    create_res = client.post("/users", json={"name": "Dave", "email": "dave@example.com"})
    user_id = create_res.json()["id"]
    res = client.delete(f"/users/{user_id}")
    assert res.status_code == 204
    res = client.get(f"/users/{user_id}")
    assert res.status_code == 404


def test_delete_user_not_found():
    res = client.delete("/users/nonexistent")
    assert res.status_code == 404
