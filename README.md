
# Task Manager API – DevOps Project

**Developer:** Emine Ugur  
**Course:** ESOF401 – Software Deployment and Maintenance

## Project Overview

This project demonstrates the deployment, automated testing,
continuous integration, monitoring, and centralized logging
of a RESTful Task Manager API developed with Python and Flask.

## Technologies Used

- Python 3.13
- Flask
- Pytest
- Docker
- Docker Compose
- GitHub Actions
- Prometheus
- Grafana
- Grafana Loki
- Grafana Alloy

## API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | / | Welcome message |
| GET | /health | Application health check |
| GET | /tasks | Retrieve all tasks |
| POST | /tasks | Create a new task |
| GET | /metrics | Prometheus metrics |

## Installation and Deployment

Prerequisites:

- Git
- Docker Desktop
- Docker Compose

Clone the repository:

```bash
git clone https://github.com/emineugrr/task-manager-devops.git
cd task-manager-devops
```

Build and start the services:

```bash
docker compose up -d --build
```

Check container status:

```bash
docker compose ps -a
```

The loki-init container exits successfully after preparing
the Loki storage permissions.

## Service URLs

| Service | URL |
|---------|-----|
| Task Manager API | http://localhost:8000 |
| Health Check | http://localhost:8000/health |
| Metrics | http://localhost:8000/metrics |
| Prometheus | http://localhost:9090 |
| Grafana | http://localhost:3000 |
| Loki | http://localhost:3100 |

## API Usage

Retrieve tasks:

```bash
curl http://localhost:8000/tasks
```

Create a task:

```bash
curl -X POST http://localhost:8000/tasks \
-H "Content-Type: application/json" \
-d '{"title":"Complete DevOps assignment"}'
```

Generate a validation warning:

```bash
curl -X POST http://localhost:8000/tasks \
-H "Content-Type: application/json" \
-d '{"title":""}'
```

## Automated Testing

Install dependencies and run the tests:

```bash
pip install -r requirements.txt
python -m pytest -v
```

The application includes six automated tests covering
successful requests, validation, health checks,
and internal error handling.

## CI/CD Pipeline

GitHub Actions automatically executes the following stages:

1. Checkout source code
2. Set up Python
3. Install dependencies
4. Run automated tests
5. Build the Docker image

The workflow is defined in `.github/workflows/ci.yml`.

## Monitoring

Prometheus collects application metrics from the `/metrics`
endpoint every five seconds.

The Grafana dashboard contains four panels:

- Total HTTP Requests
- Failed HTTP Requests
- HTTP Requests by Status
- Average Response Time

The Prometheus data source and dashboard are automatically
configured through Grafana provisioning.

## Centralized Logging

The application generates structured JSON logs with
INFO, WARNING, and ERROR levels.

Grafana Alloy collects application logs and forwards them
to Loki. Grafana Explore provides log visualization
and filtering using LogQL.

All application logs:

```logql
{job="task-manager"}
```

Warning logs:

```logql
{job="task-manager"} | json | level="WARNING"
```

Error logs:

```logql
{job="task-manager"} | json | level="ERROR"
```

The Loki data source is automatically provisioned.

## System Architecture

`
```mermaid
flowchart TD
    A[Client] -->|HTTP Requests| B
    subgraph Docker Compose
        B[Flask Task Manager API]
        C[Prometheus] -->|Scrape /metrics| B
        B -->|JSON Logs| J[Shared Log Volume]
        J --> D[Grafana Alloy]
        D --> E[Loki]
        F[Grafana] -->|PromQL| C
        F -->|LogQL| E
    end
    G[GitHub Repository] --> H[GitHub Actions]
    H --> I[Build - Test - Package]
```


## Project Structure

```text
task-manager-devops/
├── .github/workflows/ci.yml
├── tests/test_app.py
├── grafana/
│   ├── dashboards/
│   └── provisioning/
├── loki/loki-config.yml
├── alloy/config.alloy
├── app.py
├── Dockerfile
├── docker-compose.yml
├── prometheus.yml
├── requirements.txt
├── .gitignore
├── .dockerignore
└── README.md
```

## Limitations

- Task data is stored in memory.
- The deployment is designed for local educational use.
- The CI/CD workflow builds and tests the Docker image
  but does not deploy to a remote production server.

## Stopping the Services

```bash
docker compose down
```

## Author

Emine Ugur  

