# Data Model: Todo Chatbot Kubernetes Deployment

## Container Images
- **frontend-image**: Docker image for the Next.js frontend application
  - Properties: tag, registry, digest, size
  - Lifecycle: build, tag, push, pull

- **backend-image**: Docker image for the FastAPI backend application
  - Properties: tag, registry, digest, size
  - Lifecycle: build, tag, push, pull

## Kubernetes Resources
- **Deployment**: Controls application replicas and rollout strategy
  - Properties: replicas, selector, template, strategy
  - Relationships: owns Pods

- **Service**: Provides network access to application Pods
  - Properties: type, ports, selector
  - Relationships: targets Pods

- **Pod**: Individual container instance running application
  - Properties: containers, volumes, node selector
  - Relationships: owned by Deployment

## Helm Chart Components
- **Values**: Configuration parameters for the deployment
  - Properties: image tags, resource limits, environment variables

- **Templates**: Kubernetes manifest templates
  - Properties: deployment.yaml, service.yaml, ingress.yaml, configmap.yaml

## Environment Configuration
- **ConfigMap**: Stores non-sensitive configuration data
  - Properties: key-value pairs, namespace, labels

- **Secret**: Stores sensitive configuration data
  - Properties: encrypted key-value pairs, namespace, labels