# To-do API

A small to-do list API in Python (Flask), used to practise Docker, Kubernetes on AWS, GitHub Actions, Prometheus and Grafana.

## Endpoints

| Method | Path | What it does |
|---|---|---|
| GET | `/` | Says the app is running |
| GET | `/health` | Health check for Kubernetes |
| GET | `/todos` | List all tasks |
| POST | `/todos` | Add a task. Body: `{"title": "Buy milk"}` |
| PUT | `/todos/<id>/done` | Mark a task as done |
| DELETE | `/todos/<id>` | Delete a task |
| GET | `/metrics` | Metrics for Prometheus |

Tasks are stored in memory, so they reset when the app restarts.

## Run it locally

```bash
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt pytest

python app.py                    # runs on http://localhost:5000
pytest                           # runs the tests
```
