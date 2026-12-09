# todo-app

A simple to-do API in Python (Flask). I built it to practise Docker, Kubernetes, GitHub Actions, AWS EKS, Prometheus and Grafana.

```
git push → GitHub Actions (test + build) → Docker Hub → Kubernetes (minikube / AWS EKS) → Prometheus → Grafana
```

## Tools

Python, Flask, Gunicorn, pytest, Docker, Kubernetes, GitHub Actions, AWS EKS, Prometheus, Grafana

## API

| Method | Path | What it does |
|---|---|---|
| GET | `/todos` | list tasks |
| POST | `/todos` | add a task |
| PUT | `/todos/<id>/done` | mark a task done |
| DELETE | `/todos/<id>` | delete a task |
| GET | `/health` | health check |
| GET | `/metrics` | metrics for Prometheus |

## Run locally

```bash
python3 -m venv venv
source venv/bin/activate
python3 -m pip install -r requirements.txt pytest
pytest
python3 app.py
```

## Docker

```bash
docker build -t todo-app:v1 .
docker run -d -p 5001:5000 todo-app:v1
curl http://127.0.0.1:5001/todos
```

## Kubernetes (minikube)

```bash
minikube start
kubectl apply -f deployment.yml
kubectl apply -f prometheus-config.yml
minikube service todo-app-service --url
```

## CI

On every push to main, GitHub Actions runs the tests. If they pass, it builds the image and pushes it to Docker Hub, tagged with the commit SHA.

## AWS EKS

```bash
eksctl create cluster --name todo-cluster --region ap-south-1 --nodes 2 --node-type t3.small
kubectl apply -f deployment.yml
kubectl apply -f prometheus-config.yml
kubectl get svc
```

For EKS, I used the image built by GitHub Actions (amd64) and changed the Service type to `LoadBalancer`. After testing, I deleted everything:

```bash
kubectl delete -f prometheus-config.yml
kubectl delete -f deployment.yml
eksctl delete cluster --name todo-cluster --region ap-south-1
```

## Monitoring

Prometheus scrapes the app's `/metrics` every 15 seconds. Grafana uses Prometheus as its data source and shows requests per second, errors, and whether the app is up.
