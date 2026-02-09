# Troubleshooting Guide

## Common Issues and Solutions

### 1. Backend Pod CrashLoopBackOff

**Symptom**: Backend pod repeatedly crashes with status `CrashLoopBackOff`

**Common Causes**:
- Missing environment variables
- Invalid database connection string
- Missing API keys

**Solution**:
```bash
# Check pod logs
kubectl logs -n default <backend-pod-name> --tail=100

# Common fixes:
# 1. Ensure all required environment variables are set in values.yaml
# 2. Verify GEMINI_API_KEY is provided
# 3. Check DATABASE_URL format
# 4. Ensure ALLOWED_HOSTS includes ["*"] or specific hosts
```

**Environment Variables Checklist**:
- ✅ DATABASE_URL
- ✅ JWT_SECRET_KEY
- ✅ GEMINI_API_KEY
- ✅ GEMINI_MODEL_NAME
- ✅ GEMINI_BASE_URL
- ✅ DEBUG
- ✅ ALLOWED_ORIGINS
- ✅ ALLOWED_HOSTS

### 2. Health Check Failures (400 Bad Request)

**Symptom**: Pods show as not ready, health checks return 400 status

**Cause**: TrustedHostMiddleware rejecting requests from Kubernetes pod network

**Solution**:
```yaml
# In values.yaml, add to backend.env:
- name: ALLOWED_HOSTS
  value: '["*"]'
```

Then upgrade:
```bash
helm upgrade todo-chatbot ./my-app --namespace default
```

### 3. Health Check Failures (Connection Refused)

**Symptom**: Health probes fail with "connection refused"

**Cause**: Application not ready when probes start

**Solution**:
```yaml
# In values.yaml, add initialDelaySeconds to probes:
livenessProbe:
  httpGet:
    path: /health
    port: http
  initialDelaySeconds: 30
  periodSeconds: 10
readinessProbe:
  httpGet:
    path: /health
    port: http
  initialDelaySeconds: 30
  periodSeconds: 10
```

### 4. Image Pull Errors

**Symptom**: Pods fail with `ImagePullBackOff` or `ErrImagePull`

**Cause**: Images not available in Minikube's Docker daemon

**Solution**:
```bash
# Verify images are loaded
minikube image ls | grep todo

# If missing, load them:
minikube image load todo-frontend:v1.0.0
minikube image load todo-backend:v1.0.0

# Ensure pullPolicy is set to Never in values.yaml:
image:
  pullPolicy: Never
```

### 5. Helm Upgrade Conflicts

**Symptom**: `helm upgrade` fails with "conflict with kubectl.exe using apps/v1: .spec.replicas"

**Cause**: Manual kubectl scale commands conflict with Helm-managed state

**Solution**:
```bash
# Update values.yaml to match current replica count
# Then run upgrade:
helm upgrade todo-chatbot ./my-app --namespace default

# Alternative: Use Helm for all scaling operations
```

### 6. Service Not Accessible

**Symptom**: Cannot access services via `minikube service` command

**Cause**: Services are ClusterIP type (internal only)

**Solution**:
```bash
# Use minikube service to create tunnel:
minikube service todo-chatbot-frontend --url -n default
minikube service todo-chatbot-backend --url -n default

# Or change service type to NodePort in values.yaml:
service:
  type: NodePort
```

### 7. Ingress Not Working

**Symptom**: Cannot access application via ingress hostname

**Cause**: Ingress controller not enabled or hosts file not configured

**Solution**:
```bash
# Enable ingress addon
minikube addons enable ingress

# Add to /etc/hosts (Linux/Mac) or C:\Windows\System32\drivers\etc\hosts (Windows):
<minikube-ip> chart-example.local

# Get Minikube IP:
minikube ip
```

### 8. Pods Stuck in Pending State

**Symptom**: Pods remain in `Pending` status

**Cause**: Insufficient cluster resources

**Solution**:
```bash
# Check node resources
kubectl describe nodes

# Reduce resource requests in values.yaml:
resources:
  requests:
    cpu: 100m
    memory: 128Mi

# Or increase Minikube resources:
minikube stop
minikube start --cpus=4 --memory=8192
```

### 9. Database Connection Errors

**Symptom**: Backend logs show database connection failures

**Cause**: Invalid DATABASE_URL or database not accessible

**Solution**:
```bash
# Verify DATABASE_URL format:
postgresql://user:password@host:port/database?sslmode=require

# For external databases, ensure network connectivity
# For local databases, use host.minikube.internal instead of localhost
```

### 10. Frontend Cannot Connect to Backend

**Symptom**: Frontend shows API errors or cannot fetch data

**Cause**: CORS configuration or incorrect backend URL

**Solution**:
```yaml
# In values.yaml, ensure ALLOWED_ORIGINS includes frontend URL:
- name: ALLOWED_ORIGINS
  value: "http://localhost:3000,http://127.0.0.1:3000"

# Frontend should use Kubernetes service name for backend:
# http://todo-chatbot-backend:8000
```

## Diagnostic Commands

### Check Overall Status
```bash
# All resources
kubectl get all -n default

# Specific resources
kubectl get pods -n default
kubectl get services -n default
kubectl get deployments -n default
kubectl get ingress -n default
```

### View Logs
```bash
# Specific pod
kubectl logs -n default <pod-name>

# All pods with label
kubectl logs -n default -l app=todo-chatbot-backend --tail=100

# Follow logs in real-time
kubectl logs -n default <pod-name> -f
```

### Describe Resources
```bash
# Pod details and events
kubectl describe pod -n default <pod-name>

# Deployment details
kubectl describe deployment -n default todo-chatbot-backend

# Service details
kubectl describe service -n default todo-chatbot-backend
```

### Execute Commands in Pods
```bash
# Open shell in pod
kubectl exec -it -n default <pod-name> -- /bin/sh

# Run single command
kubectl exec -n default <pod-name> -- env
```

### Check Resource Usage
```bash
# Enable metrics server (if not enabled)
minikube addons enable metrics-server

# View resource usage
kubectl top nodes
kubectl top pods -n default
```

## Cleanup Procedures

### Remove Deployment
```bash
# Uninstall Helm release
helm uninstall todo-chatbot --namespace default

# Verify removal
kubectl get all -n default
```

### Clean Up Images
```bash
# Remove images from Minikube
minikube image rm todo-frontend:v1.0.0
minikube image rm todo-backend:v1.0.0

# Remove images from Docker
docker rmi todo-frontend:v1.0.0
docker rmi todo-backend:v1.0.0
```

### Stop Minikube
```bash
# Stop cluster
minikube stop

# Delete cluster (complete cleanup)
minikube delete
```

### Reset Everything
```bash
# Complete reset
minikube delete
docker system prune -a
minikube start
```

## Getting Help

### Helm Commands
```bash
# List releases
helm list -n default

# Get release history
helm history todo-chatbot -n default

# Get release values
helm get values todo-chatbot -n default

# Rollback to previous revision
helm rollback todo-chatbot <revision> -n default
```

### Kubernetes Events
```bash
# View cluster events
kubectl get events -n default --sort-by='.lastTimestamp'

# Watch events in real-time
kubectl get events -n default --watch
```

## Performance Optimization

### Adjust Resource Limits
```yaml
# In values.yaml, tune based on actual usage:
resources:
  limits:
    cpu: 1000m      # Increase if CPU throttling
    memory: 1Gi     # Increase if OOMKilled
  requests:
    cpu: 500m       # Minimum guaranteed
    memory: 512Mi   # Minimum guaranteed
```

### Enable Autoscaling
```yaml
# In values.yaml:
autoscaling:
  enabled: true
  minReplicas: 2
  maxReplicas: 5
  targetCPUUtilizationPercentage: 80
```

## Contact and Support

For additional help:
1. Check Kubernetes documentation: https://kubernetes.io/docs/
2. Check Helm documentation: https://helm.sh/docs/
3. Check Minikube documentation: https://minikube.sigs.k8s.io/docs/
4. Review application logs for specific error messages
