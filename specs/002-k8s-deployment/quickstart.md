# Quickstart Guide: Cloud Native Todo Chatbot Kubernetes Deployment

## Prerequisites
- Docker Desktop with AI Agent (Gordon) enabled
- Minikube running locally
- Helm 3.x installed
- kubectl-ai plugin installed
- kagent installed and configured

## Environment Setup
1. Start Minikube cluster:
   ```bash
   minikube start
   ```

2. Verify all tools are accessible:
   ```bash
   docker --version
   kubectl version
   helm version
   kubectl ai --help  # if supported
   kagent --help      # if supported
   ```

## Implementation Steps

### 1. Containerize Applications
Using Docker AI Agent (Gordon):
```bash
# Navigate to frontend directory and containerize
cd frontend/
docker ai create Dockerfile for this Next.js application
docker build -t todo-frontend:latest .

# Navigate to backend directory and containerize
cd ../backend/
docker ai create Dockerfile for this FastAPI application
docker build -t todo-backend:latest .
```

### 2. Create Helm Chart
Using kagent to create a basic Helm chart structure:
```bash
mkdir -p todo-chatbot-chart
kagent create basic Helm chart for Todo Chatbot deployment
```

### 3. Deploy to Minikube
Using kubectl-ai for deployment:
```bash
kubectl ai deploy Helm chart ./todo-chatbot-chart to current cluster
```

### 4. Verify Deployment
Using kubectl-ai to check status:
```bash
kubectl ai show status of all resources in todo-chatbot namespace
```

## Verification Steps
1. Confirm all pods are running:
   ```bash
   kubectl get pods
   ```

2. Confirm services are accessible:
   ```bash
   kubectl get services
   ```

3. Access the application:
   ```bash
   minikube service [frontend-service-name] --url
   ```

## Troubleshooting
- If Docker AI Agent doesn't work: Use traditional Dockerfile creation
- If kubectl-ai doesn't work: Use standard kubectl commands
- If kagent doesn't work: Use standard Kubernetes tools