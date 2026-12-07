from flask import Flask, jsonify, request
from prometheus_flask_exporter import PrometheusMetrics

app = Flask(__name__)

# Adds a /metrics page that Prometheus can read.
# group_by="url_rule" records "/todos/<int:todo_id>" instead of
# "/todos/1", "/todos/2" and so on, so the number of metrics stays small.
metrics = PrometheusMetrics(app, group_by="url_rule")

# Tasks are kept in memory, so they disappear when the app restarts.
todos = []
next_id = 1


@app.get("/")
def home():
    return {"message": "To-do API is running. Try GET /todos"}


@app.get("/health")
def health():
    return {"status": "ok"}


@app.get("/todos")
def list_todos():
    return jsonify(todos)


@app.post("/todos")
def add_todo():
    global next_id
    data = request.get_json(silent=True)
    if not isinstance(data, dict):
        data = {}
    title = data.get("title")
    if not isinstance(title, str) or not title.strip():
        return {"error": "title is required"}, 400

    todo = {"id": next_id, "title": title.strip(), "done": False}
    todos.append(todo)
    next_id += 1
    return todo, 201


@app.put("/todos/<int:todo_id>/done")
def mark_done(todo_id):
    for todo in todos:
        if todo["id"] == todo_id:
            todo["done"] = True
            return todo
    return {"error": "todo not found"}, 404


@app.delete("/todos/<int:todo_id>")
def delete_todo(todo_id):
    for todo in todos:
        if todo["id"] == todo_id:
            todos.remove(todo)
            return {"deleted": todo_id}
    return {"error": "todo not found"}, 404


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
