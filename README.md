# DevOps Portfolio Platform

A containerized Flask application with automated CI/CD, monitoring, alerting, and visualization using Docker, GitHub Actions, Prometheus, Alertmanager, and Grafana.

## Project Overview

The DevOps Portfolio Platform demonstrates practical DevOps engineering concepts by deploying a Flask API using Docker and Docker Compose, monitoring application metrics with Prometheus, managing alerts through Alertmanager, and visualizing system performance using Grafana.

The project also includes GitHub Actions workflows for automated testing and Docker image publishing.

## Architecture

```text
                 Developer
                     |
                     v
                GitHub Repo
                     |
              GitHub Actions
                     |
             Automated Tests
                     |
                Docker Build
                     |
                Docker Hub
                     |
                     v
              Docker Compose
                     |
          +----------+----------+
          |          |          |
          v          v          v
       Flask API  Prometheus  Grafana
          |          |          |
          |       Alert Rules   |
          |          |          |
          |          v          |
          |     Alertmanager    |
          |                     |
          +---- Metrics --------+
                     |
                     v
               Monitoring
                Dashboard
```

## Technology Stack

| Technology | Purpose |
|---|---|
| Python 3.12 | Application development |
| Flask | REST API |
| Gunicorn | Production WSGI server |
| Docker | Containerization |
| Docker Compose | Multi-container management |
| GitHub Actions | CI/CD automation |
| Docker Hub | Container image registry |
| Prometheus | Metrics collection |
| Alertmanager | Alert management |
| Grafana | Monitoring dashboards |
| Pytest | Automated testing |
| Ubuntu / WSL2 | Local development environment |

## Features

- Flask-based API application.
- Dockerized application using Python 3.12.
- Gunicorn production server.
- Docker health checks.
- Multi-container deployment using Docker Compose.
- Prometheus metrics collection every 15 seconds.
- Grafana dashboard provisioning.
- Persistent Grafana storage using Docker volumes.
- Alertmanager integration.
- Automated application testing with Pytest.
- GitHub Actions CI/CD workflows.
- Docker image build and publishing to Docker Hub.
- API failure and recovery alert testing.

## Application Endpoints

| Endpoint | Description |
|---|---|
| `/` | Application information and status |
| `/health` | Application health check |
| `/metrics` | Prometheus metrics |
| `/test_error` | Intentional HTTP 500 error testing |

## Monitoring and Alerting

Prometheus collects application metrics from the Flask API.

Configured alert rules:

| Alert | Condition | Severity |
|---|---|---|
| DevOpsAPIIsDown | API unavailable for 1 minute | Critical |
| HighAPIResponseTime | Average response time above 1 second for 2 minutes | Warning |
| HighHTTP5xxErrors | More than 5 HTTP 5xx errors in 5 minutes | Critical |

Alertmanager receives alerts from Prometheus.

Grafana provides monitoring dashboards for API request rate and memory usage.

## CI/CD Pipeline

GitHub Actions automates the development workflow.

### Flask CI Pipeline

- Triggered on pushes and pull requests to `main`.
- Sets up Python 3.12.
- Installs dependencies.
- Executes automated Pytest tests.

### Docker CI/CD Pipeline

- Triggered on pushes and pull requests to `main`.
- Sets up Python 3.12.
- Runs automated tests.
- Builds the Docker image.
- Authenticates with Docker Hub using GitHub Secrets.
- Pushes the Docker image on pushes to `main`.

## Docker Hub

Published Docker image:

`shreexn/devops-portfolio-platform:v1`

Pull the image:

```bash
docker pull shreexn/devops-portfolio-platform:v1
```

## Local Setup

### Prerequisites

- Docker Desktop with WSL2 integration, or Docker Engine and Docker Compose.
- Git.
- Ubuntu or another Linux environment.

### Clone Repository

```bash
git clone https://github.com/shindeshrikant2280-oss/devops-project.git

cd devops-project
```

### Start Application

```bash
docker compose up -d --build
```

### Check Containers

```bash
docker compose ps
```

### Access Services

| Service | URL |
|---|---|
| Flask API | http://localhost:5000 |
| API Health | http://localhost:5000/health |
| Prometheus | http://localhost:9090 |
| Alertmanager | http://localhost:9093 |
| Grafana | http://localhost:3000 |

### Stop Application

```bash
docker compose down
```

## Testing

Check API health:

```bash
curl http://localhost:5000/health
```

Check Prometheus metrics:

```bash
curl http://localhost:5000/metrics
```

Test intentional server error:

```bash
curl -i http://localhost:5000/test_error
```

Run automated tests:

```bash
python -m pytest -v
```

## Project Learning Outcomes

Through this project, I gained practical experience with:

- Linux and command-line operations.
- Docker images, containers, and volumes.
- Docker Compose networking and service management.
- Flask application deployment.
- Prometheus monitoring and alert rules.
- Grafana dashboards.
- Alertmanager integration.
- Git and GitHub workflows.
- GitHub Actions automation.
- Docker Hub image publishing.
- Application health checks and troubleshooting.

## Future Improvements

- Kubernetes deployment.
- Terraform infrastructure automation.
- Cloud deployment using Microsoft Azure.
- Advanced security and reliability practices.
- Improved alert notification integrations.

## Author

**DevOps Portfolio Project**

GitHub: https://github.com/shindeshrikant2280-oss/devops-project

Docker Hub: https://hub.docker.com/u/shreexn

---

*Built as a hands-on DevOps engineering portfolio project.*
