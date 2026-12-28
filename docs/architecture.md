
# DevOps Portfolio Platform – Architecture

## System Architecture

```mermaid
flowchart TD
    A[Developer] --> B[GitHub Repository]

    B --> C[GitHub Actions]

    C --> D[Automated Tests - Pytest]
    D --> E[Docker Image Build]
    E --> F[Docker Hub]

    A --> G[Docker Compose - Local Build]
    subgraph LOCAL["Local Docker Compose Environment"]
        G --> H[Flask API]
        I[Gunicorn] --> H
        H --> J[Docker Healthcheck]

        H --> K[Prometheus Metrics]
        K --> L[Prometheus]

        L --> M[Alert Rules]
        M --> N[Alertmanager]

        L --> O[Grafana]
        O --> P[Monitoring Dashboard]
    end
```

## Architecture Components

| Component | Responsibility |
|---|---|
| GitHub | Source code management |
| GitHub Actions | Automated CI/CD workflows |
| Pytest | Automated application testing |
| Docker | Application containerization |
| Docker Hub | Docker image registry |
| Docker Compose | Multi-container orchestration |
| Flask | API application |
| Gunicorn | Production application server |
| Prometheus | Metrics collection and alert evaluation |
| Alertmanager | Alert management |
| Grafana | Monitoring visualization |

## Monitoring Flow

1. Flask API exposes application metrics.
2. Prometheus scrapes metrics every 15 seconds.
3. Prometheus evaluates configured alert rules.
4. Alertmanager receives alerts from Prometheus.
5. Grafana visualizes monitoring metrics.

## Deployment Flow

1. Developer pushes code to GitHub.
2. GitHub Actions runs automated tests.
3. Docker workflow builds the application image.
4. On push to `main`, the workflow authenticates with Docker Hub and pushes the image.
5. Docker Compose manages the local application and monitoring services.
