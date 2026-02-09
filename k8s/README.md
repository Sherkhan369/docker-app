# Todo Chatbot Kubernetes Deployment

## Overview

This document describes the Kubernetes deployment of the Todo Chatbot application using Helm Charts on a local Minikube cluster.

## Architecture

The deployment consists of:
- **Frontend**: Next.js application (2 replicas)
- **Backend**: FastAPI application (2 replicas)
- **Services**: ClusterIP services for internal communication
- **Ingress**: HTTP routing for external access

## Prerequisites

- Docker Desktop (v29.2.0+)
- Minikube (v1.38.0+)
- Helm (v4.1.0+)
- kubectl (v1.34.1+)

## Deployment Structure

```
my-app/
├── Chart.yaml              # Helm chart metadata
├── values.yaml             # Configuration values
└── templates/
    ├── frontend-deployment.yaml
    ├── frontend-service.yaml
    ├── backend-deployment.yaml
    ├── backend-service.yaml
    ├── ingress.yaml
    └── serviceaccount.yaml
```

## Docker Images

- **Frontend**: `todo-frontend:v1.0.0`
- **Backend**: `todo-backend:v1.0.0`

Both images are loaded into Minikube's Docker daemon using:
```bash
minikube image load todo-frontend:v1.0.0
minikube image load todo-backend:v1.0.0
```

## Deployment Steps

### 1. Start Minikube
```bash
minikube start
```

### 2. Build Docker Images
```bash
# Frontend
cd frontend/
docker build -t todo-frontend:v1.0.0 .

# Backend
cd ../backend/
docker build -t todo-backend:v1.0.0 .
```

### 3. Load Images into Minikube
```bash
minikube image load todo-frontend:v1.0.0
minikube image load todo-backend:v1.0.0
```

### 4. Deploy with Helm
```bash
helm install todo-chatbot ./my-app --namespace default
```

### 5. Verify Deployment
```bash
kubectl get pods -n default
kubectl get services -n default
kubectl get deployments -n default
```

## Configuration

### Frontend Configuration
- **Port**: 3000
- **Replicas**: 2
- **Image Pull Policy**: Never (local images)
- **Resource Limits**: 500m CPU, 512Mi Memory
- **Resource Requests**: 250m CPU, 256Mi Memory

### Backend Configuration
- **Port**: 8000
- **Replicas**: 2
- **Image Pull Policy**: Never (local images)
- **Resource Limits**: 500m CPU, 512Mi Memory
- **Resource Requests**: 250m CPU, 256Mi Memory

### Environment Variables (Backend)
- `DATABASE_URL`: PostgreSQL connection string
- `JWT_SECRET_KEY`: JWT signing key
- `GEMINI_API_KEY`: Gemini AI API key
- `GEMINI_MODEL_NAME`: gemini-2.5-flash
- `GEMINI_BASE_URL`: Gemini API base URL
- `DEBUG`: true
- `ALLOWED_ORIGINS`: CORS allowed origins
- `ALLOWED_HOSTS`: Allowed host headers

## Health Checks

### Frontend
- **Liveness Probe**: HTTP GET / on port 3000
- **Readiness Probe**: HTTP GET / on port 3000

### Backend
- **Liveness Probe**: HTTP GET /health on port 8000 (30s initial delay)
- **Readiness Probe**: HTTP GET /health on port 8000 (30s initial delay)

## Accessing the Application

### Using Minikube Service
```bash
# Frontend
minikube service todo-chatbot-frontend --url -n default

# Backend
minikube service todo-chatbot-backend --url -n default
```

### Using Ingress
The application is accessible via ingress at `chart-example.local` (requires hosts file configuration).

## Scaling

### Manual Scaling
```bash
# Scale frontend
kubectl scale deployment todo-chatbot-frontend --replicas=3 -n default

# Scale backend
kubectl scale deployment todo-chatbot-backend --replicas=3 -n default
```

### Update Helm Values
Edit `values.yaml` and update `replicaCount`, then:
```bash
helm upgrade todo-chatbot ./my-app --namespace default
```

## Monitoring

### Check Pod Status
```bash
kubectl get pods -n default -o wide
```

### View Logs
```bash
# Frontend logs
kubectl logs -n default -l app=todo-chatbot-frontend --tail=100

# Backend logs
kubectl logs -n default -l app=todo-chatbot-backend --tail=100
```

### Describe Resources
```bash
kubectl describe deployment todo-chatbot-frontend -n default
kubectl describe deployment todo-chatbot-backend -n default
```

## Updating the Deployment

### Update Configuration
1. Edit `my-app/values.yaml`
2. Run: `helm upgrade todo-chatbot ./my-app --namespace default`

### Update Images
1. Rebuild Docker images with new tags
2. Load images into Minikube
3. Update `values.yaml` with new image tags
4. Run: `helm upgrade todo-chatbot ./my-app --namespace default`

## Cleanup

See [TROUBLESHOOTING.md](./TROUBLESHOOTING.md) for cleanup procedures.

## Status

- **Deployment Date**: 2026-02-09
- **Helm Chart Version**: 0.1.0
- **Application Version**: 1.16.0
- **Status**: Deployed and Running
- **Frontend Replicas**: 2/2 Running
- **Backend Replicas**: 2/2 Running
