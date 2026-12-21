# AI Excel Analyst - DevOps
FastAPI backend (Python, pandas) for Excel/CSV upload, AI query and financial scorecard.
Frontend folder in repo is empty, so deployment exposes FastAPI Swagger UI at /docs.
Ports: Docker Compose 8001, Kubernetes NodePort 30081, namespace ai-excel.
Replace backend/main.py with the main.py in this package (adds /metrics endpoint).
