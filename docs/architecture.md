# DevOps Portfolio Platform – Architecture

## System Architecture

```mermaid
flowchart TD
    A[Developer] --> B[GitHub Repository]
    B --> C[GitHub Actions]
    C --> D[Pytest Automated Tests]
    D --> E[Docker Image Build]
    E --> F[Trivy Security Scan]
    F --> G[Docker Hub]

    A --> H[Docker Compose]
    subgraph LOCAL["Local Docker Environment"]
        H --> I[Flask API]
        J[Gunicorn] --> I
        I --> K[Docker Health Check]
        I --> L[Prometheus Metrics]
        L --> M[Prometheus]
        M --> N[Alert Rules]
        N --> O[Alertmanager]
        M --> P[Grafana]
        P --> Q[Monitoring Dashboard]
    end


```

## Architecture Components

| Component | Responsibility |
|---|---|
| GitHub | Source code management |
| GitHub Actions | Automated CI/CD |
| Pytest | Automated application testing |
| Docker | Application containerization |
| Trivy | Container vulnerability scanning |
| Docker Hub | Docker image registry |
| Docker Compose | Multi-container management |
| Flask | API application |
| Gunicorn | Production WSGI server |
| Prometheus | Metrics collection and alert evaluation |
| Alertmanager | Alert management |
| Grafana | Monitoring visualization |

## Monitoring Flow

1. Flask API exposes application metrics.
2. Prometheus scrapes metrics every 15 seconds.
3. Prometheus evaluates configured alert rules.
4. Alertmanager receives alerts from Prometheus.
5. Grafana queries Prometheus and visualizes monitoring metrics.

## CI/CD Flow

1. Developer pushes code to GitHub.
2. GitHub Actions runs automated Pytest tests.
3. Docker builds the application image.
4. Trivy scans the image for vulnerabilities.
5. On pushes to main, the workflow publishes versioned and latest images to Docker Hub.

## Local Deployment Flow

1. Docker Compose builds the Flask application image locally.
2. Gunicorn serves the Flask API.
3. Docker health checks monitor application health.
4. Prometheus, Alertmanager and Grafana provide monitoring and alerting.
