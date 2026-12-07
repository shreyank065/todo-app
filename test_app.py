import pytest

import app as todo_app


@pytest.fixture
def client():
    # Start every test with an empty list.
    todo_app.todos.clear()
    todo_app.next_id = 1
    return todo_app.app.test_client()


def test_health(client):
    res = client.get("/health")
    assert res.status_code == 200
    assert res.get_json() == {"status": "ok"}


def test_add_and_list(client):
    res = client.post("/todos", json={"title": "Learn Docker"})
    assert res.status_code == 201
    assert res.get_json() == {"id": 1, "title": "Learn Docker", "done": False}

    res = client.get("/todos")
    assert res.get_json() == [{"id": 1, "title": "Learn Docker", "done": False}]


def test_title_is_required(client):
    assert client.post("/todos", json={}).status_code == 400
    assert client.post("/todos", json={"title": "   "}).status_code == 400
    assert client.post("/todos").status_code == 400


def test_mark_done(client):
    client.post("/todos", json={"title": "Learn Kubernetes"})
    res = client.put("/todos/1/done")
    assert res.status_code == 200
    assert res.get_json()["done"] is True


def test_delete(client):
    client.post("/todos", json={"title": "Learn AWS"})
    assert client.delete("/todos/1").status_code == 200
    assert client.get("/todos").get_json() == []


def test_unknown_todo_returns_404(client):
    assert client.put("/todos/99/done").status_code == 404
    assert client.delete("/todos/99").status_code == 404


def test_metrics_page(client):
    client.get("/todos")
    res = client.get("/metrics")
    assert res.status_code == 200
    assert "flask_http_request_total" in res.get_data(as_text=True)
