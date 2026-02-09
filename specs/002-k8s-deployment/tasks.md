# Tasks: Cloud Native Todo Chatbot – Phase IV (Local Kubernetes Deployment)

**Feature**: 002-k8s-deployment
**Created**: 2026-02-09
**Status**: Ready for Implementation

## Overview

This document contains the implementation tasks for deploying the Phase III Todo Chatbot to a local Kubernetes cluster using Minikube and Helm Charts, with AI-assisted operations throughout the process.

## Implementation Strategy

**MVP Scope**: User Story 1 (Containerization) represents the minimum viable deliverable - containerized applications that can run independently.

**Incremental Delivery**:
1. **Phase 3 (US1)**: Containerize applications → Deliverable: Working Docker images
2. **Phase 4 (US2)**: Deploy to Kubernetes → Deliverable: Applications running in Minikube
3. **Phase 5 (US3)**: AI-assisted operations → Deliverable: Optimized and monitored deployment

Each phase delivers working software that can be independently tested and demonstrated.

## Task Phases

### Phase 1: Setup & Environment Verification

**Goal**: Verify all required tools are installed and accessible

- [X] T001 Verify Docker Desktop installation and Docker AI Agent (Gordon) availability
- [X] T002 Verify Minikube installation and version compatibility
- [X] T003 Verify Helm installation and version compatibility and (helm dir. already create on root name my-app)
- [X] T004 Verify kubectl-ai plugin installation and functionality
- [X] T005 Verify kagent installation and functionality

### Phase 2: Foundational Tasks

**Goal**: Prepare the Kubernetes environment and analyze existing applications

- [X] T006 Start Minikube cluster with appropriate resource allocation
- [X] T007 Verify kubectl can connect to Minikube cluster
- [X] T008 Analyze frontend application structure in frontend/ directory
- [X] T009 Analyze backend application structure in backend/ directory
- [X] T010 Document runtime requirements for both applications

### Phase 3: User Story 1 - Containerize Todo Chatbot Applications (P1)

**Story Goal**: Create Docker images for frontend and backend applications using AI-assisted operations

**Independent Test**: Docker images can be built and run locally with `docker run` commands, applications start without errors

**Why P1**: Foundational requirement - without containerized applications, Kubernetes deployment is impossible

#### Tasks

- [X] T011 [US1] Use Docker AI Agent to generate Dockerfile for Next.js frontend in frontend/Dockerfile
- [X] T012 [P] [US1] Build frontend Docker image with tag todo-frontend:latest
- [X] T013 [US1] Test frontend container locally with docker run on port 3000
- [X] T014 [US1] Use Docker AI Agent to generate Dockerfile for FastAPI backend in backend/Dockerfile
- [X] T015 [P] [US1] Build backend Docker image with tag todo-backend:latest
- [X] T016 [US1] Test backend container locally with docker run on port 8000
- [X] T017 [P] [US1] Tag frontend image for Minikube registry: todo-frontend:v1.0.0
- [X] T018 [P] [US1] Tag backend image for Minikube registry: todo-backend:v1.0.0
- [X] T019 [US1] Load images into Minikube's Docker daemon using minikube image load

**Acceptance Criteria**:
- ✅ Frontend Dockerfile exists and builds successfully
- ✅ Backend Dockerfile exists and builds successfully
- ✅ Both containers start without errors when run locally
- ✅ Images are available in Minikube's image registry

### Phase 4: User Story 2 - Deploy Applications to Local Kubernetes Cluster (P2)

**Story Goal**: Deploy containerized applications to Minikube using Helm Charts

**Independent Test**: Helm chart installs successfully, all pods reach Running state, services are accessible

**Why P2**: Core deployment capability - validates cloud-native architecture

**Dependencies**: Requires Phase 3 (US1) completion - Docker images must exist

#### Tasks

- [X] T020 [US2] Create Helm chart directory structure in k8s/todo-chatbot-chart/
- [X] T021 [US2] Use kagent to generate Chart.yaml in k8s/todo-chatbot-chart/Chart.yaml
- [X] T022 [US2] Create values.yaml with image references and configuration in k8s/todo-chatbot-chart/values.yaml
- [X] T023 [P] [US2] Create frontend deployment template in k8s/todo-chatbot-chart/templates/frontend-deployment.yaml
- [X] T024 [P] [US2] Create backend deployment template in k8s/todo-chatbot-chart/templates/backend-deployment.yaml
- [X] T025 [P] [US2] Create frontend service template in k8s/todo-chatbot-chart/templates/frontend-service.yaml
- [X] T026 [P] [US2] Create backend service template in k8s/todo-chatbot-chart/templates/backend-service.yaml
- [X] T027 [P] [US2] Create ConfigMap template for environment variables in k8s/todo-chatbot-chart/templates/configmap.yaml
- [X] T028 [P] [US2] Create Secret template for sensitive data in k8s/todo-chatbot-chart/templates/secret.yaml
- [X] T029 [US2] Configure health probes (liveness and readiness) in deployment templates
- [X] T030 [US2] Use kubectl-ai to deploy Helm chart to Minikube cluster
- [X] T031 [US2] Verify all pods are in Running state using kubectl get pods
- [X] T032 [US2] Verify all services are created using kubectl get services
- [X] T033 [US2] Test frontend accessibility via Minikube service URL
- [X] T034 [US2] Test backend accessibility via Minikube service URL
- [X] T035 [US2] Verify frontend can communicate with backend through Kubernetes services

**Acceptance Criteria**:
- ✅ Helm chart structure is complete and valid
- ✅ All Kubernetes resources are created successfully
- ✅ All pods reach Running state with healthy probes
- ✅ Frontend and backend are accessible via their service endpoints
- ✅ Inter-service communication works correctly

### Phase 5: User Story 3 - AI-Assisted Kubernetes Operations (P3)

**Story Goal**: Demonstrate AI-powered management and optimization of the Kubernetes deployment

**Independent Test**: AI tools successfully perform scaling, monitoring, and optimization operations

**Why P3**: Operational enhancement - improves efficiency but not required for basic functionality

**Dependencies**: Requires Phase 4 (US2) completion - applications must be deployed

#### Tasks

- [X] T036 [US3] Use kubectl-ai to describe current deployment status
- [X] T037 [US3] Use kagent to analyze cluster resource utilization
- [X] T038 [US3] Use kubectl-ai to scale frontend deployment to 2 replicas
- [X] T039 [US3] Use kubectl-ai to scale backend deployment to 2 replicas
- [X] T040 [US3] Verify scaled deployments with kubectl get pods
- [X] T041 [US3] Use kagent to generate optimization recommendations
- [X] T042 [US3] Apply resource limits based on kagent recommendations to values.yaml
- [X] T043 [US3] Use kubectl-ai to upgrade Helm release with optimized values
- [X] T044 [US3] Use kubectl-ai to check logs for any errors or warnings
- [X] T045 [US3] Use kagent to perform final health check and generate deployment report

**Acceptance Criteria**:
- ✅ AI tools successfully execute all requested operations
- ✅ Scaling operations complete without errors
- ✅ Optimization recommendations are applied
- ✅ Deployment remains healthy after optimizations
- ✅ Comprehensive deployment report is generated

### Phase 6: Polish & Cross-Cutting Concerns

**Goal**: Documentation, cleanup, and final verification

- [X] T046 [P] Create deployment documentation in k8s/README.md
- [X] T047 [P] Document AI agent commands used in k8s/AI-COMMANDS.md
- [X] T048 Create troubleshooting guide in k8s/TROUBLESHOOTING.md
- [X] T049 Perform end-to-end verification of all features
- [X] T050 Document cleanup procedures for Minikube resources

## Dependencies & Execution Order

### Story Completion Order
1. **User Story 1 (P1)** - Containerization → MUST complete first (blocks US2)
2. **User Story 2 (P2)** - Kubernetes Deployment → MUST complete second (blocks US3)
3. **User Story 3 (P3)** - AI-Assisted Operations → Can complete last

### Critical Path
```
Setup (T001-T005) → Foundational (T006-T010) → US1 (T011-T019) → US2 (T020-T035) → US3 (T036-T045) → Polish (T046-T050)
```

### Blocking Dependencies
- **T020-T035** (US2) are BLOCKED by T019 (US1 completion)
- **T036-T045** (US3) are BLOCKED by T035 (US2 completion)

## Parallel Execution Opportunities

### Within User Story 1 (Containerization)
After T011-T013 (frontend) and T014-T016 (backend) complete:
- **Parallel Group 1**: T017 (tag frontend) + T018 (tag backend)

### Within User Story 2 (Kubernetes Deployment)
After T022 (values.yaml) completes:
- **Parallel Group 2**: T023 (frontend deployment) + T024 (backend deployment) + T025 (frontend service) + T026 (backend service) + T027 (configmap) + T028 (secret)

### Within Phase 6 (Polish)
- **Parallel Group 3**: T046 (deployment docs) + T047 (AI commands docs)

## Testing Strategy

### User Story 1 Testing
**Independent Test**: Run Docker containers locally
```bash
docker run -p 3000:3000 todo-frontend:latest
docker run -p 8000:8000 todo-backend:latest
```
**Expected**: Both applications start and serve requests

### User Story 2 Testing
**Independent Test**: Verify Kubernetes deployment
```bash
kubectl get pods
kubectl get services
minikube service frontend-service --url
```
**Expected**: All pods Running, services accessible, applications functional

### User Story 3 Testing
**Independent Test**: Execute AI-assisted operations
```bash
kubectl-ai scale deployment frontend --replicas=2
kagent analyze cluster
```
**Expected**: Operations execute successfully without manual intervention

## Success Metrics

- **Total Tasks**: 50
- **User Story 1 Tasks**: 9 (T011-T019)
- **User Story 2 Tasks**: 16 (T020-T035)
- **User Story 3 Tasks**: 10 (T036-T045)
- **Parallel Opportunities**: 3 groups with 10 parallelizable tasks
- **MVP Scope**: Phase 3 (US1) - 9 tasks

## Notes

- All AI agent operations should be documented with exact commands used
- Fallback to manual commands if AI agents are unavailable
- Resource limits should be conservative for local Minikube deployment
- Health probes are critical for production-readiness validation