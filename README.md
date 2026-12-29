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

GitHub Actions automates the CI/CD workflow whenever code is pushed or a pull request is created for the `main` branch.

### Advanced Docker CI/CD Pipeline

The pipeline contains two dependent jobs:

**1. Python Tests**
- Sets up Python 3.12.
- Installs application dependencies and Pytest.
- Runs automated tests.
- All tests must pass before the build job starts.

**2. Docker Build and Security Scan**
- Builds the Docker image.
- Scans the image using Trivy.
- Checks for CRITICAL and HIGH vulnerabilities.
- Stops the pipeline if qualifying vulnerabilities are detected.
- Authenticates with Docker Hub using GitHub Secrets.
- Publishes versioned and `latest` Docker image tags on pushes to `main`.

### Docker Image Tags

- Versioned image: `shreexn/devops-api:<commit-sha>`
- Latest image: `shreexn/devops-api:latest`

### Security

Trivy scans both operating system and application library vulnerabilities. Unfixed vulnerabilities are ignored by the configured scan policy.

## Docker Hub

Published Docker image: `shreexn/devops-api:latest`

Pull the latest image:

```bash
docker pull shreexn/devops-api:latest
```

Versioned images are also published using the Git commit SHA.

Docker Hub: https://hub.docker.com/r/shreexn/devops-api

## Local Setup

### Prerequisites

- Docker Desktop with WSL2 integration, or Docker Engine
- Docker Compose
- Git

### Start Services

```bash
docker compose up -d --build
```

### Verify Services

```bash
docker compose ps
```

### Application Health Check

```bash
curl http://localhost:5001/health
```

### Monitoring Interfaces

- Flask API: http://localhost:5001
- Prometheus: http://localhost:9090
- Grafana: http://localhost:3000
- Alertmanager: http://localhost:9093

## Alert Testing and Recovery

The monitoring and alerting system was tested successfully.

Verified scenarios:

- Prometheus successfully collected Flask application metrics.
- HTTP 500 errors were generated using the `/test_error` endpoint.
- HighHTTP5xxErrors alert was triggered after exceeding the configured threshold.
- Alert transitioned from PENDING to FIRING.
- Alertmanager successfully received the critical alert.
- Alert automatically resolved after the error rate returned below the threshold.

**Result:** End-to-end Prometheus alerting and Alertmanager integration verified successfully.
