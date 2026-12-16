# MLOps 03 — Docker, Containerization, and LLM Observability

**MLOps & Deployment | Data Science and AI Course**

---

## Open in Google Colab

[![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/drive/1OfdMY8AN8VNt2Dm6OZcrnc6ZfK9NGPYJ?usp=sharing)

---

## Overview

This unit takes the local model-serving application developed in the previous unit and prepares it for a more controlled runtime environment. You will package a FastAPI application into a Docker image, run it as a container, configure its connection to Ollama, and manage the services with Docker Compose.

The unit then moves from deployment to operations. You will examine application logs and runtime resources, identify the role of metrics and traces, and instrument an Ollama model call with **MLflow Tracing**.

The practical architecture keeps the API and model runtime as separate components:

```text
Client
  |
  | HTTP :8000
  v
FastAPI Container
  |
  | Ollama API
  v
Ollama Runtime
  |
  v
Qwen3 Model

FastAPI Application
  |
  | MLflow Traces
  v
MLflow Tracking Server
```

Containerizing FastAPI does not automatically package the model weights into the API image. The API and model runtime can be updated and managed independently.

## Learning Outcomes

By the end of this unit, you should be able to:

- Explain containers, images, registries, and the container lifecycle.
- Distinguish containers from virtual machines.
- Describe the Docker client, Docker Engine, and Docker Desktop.
- Install and verify Docker Desktop on Windows using the WSL 2 backend.
- Prepare a FastAPI application for containerization.
- Create a Dockerfile and `.dockerignore` file.
- Build, tag, run, inspect, stop, restart, and remove containers.
- Configure ports and environment variables.
- Use Docker Compose to manage an application and its dependencies.
- Explain container networking, service discovery, named volumes, and bind mounts.
- Distinguish logs, metrics, and traces.
- Identify useful operational metrics for LLM services.
- Instrument an Ollama model call with MLflow Tracing.
- Inspect trace inputs, outputs, spans, duration, and metadata.
- Identify reliability, monitoring, and security considerations for containerized model services.

## Table of Contents

1. [Containerization Fundamentals](#1-containerization-fundamentals)
2. [Docker Architecture and Core Objects](#2-docker-architecture-and-core-objects)
3. [Docker Desktop on Windows](#3-docker-desktop-on-windows)
4. [Preparing the FastAPI Application](#4-preparing-the-fastapi-application)
5. [Building a Docker Image](#5-building-a-docker-image)
6. [Running and Managing Containers](#6-running-and-managing-containers)
7. [Docker Compose and Service Networking](#7-docker-compose-and-service-networking)
8. [Persistent Storage and Configuration](#8-persistent-storage-and-configuration)
9. [Observability Fundamentals](#9-observability-fundamentals)
10. [MLflow Tracing for an LLM Application](#10-mlflow-tracing-for-an-llm-application)
11. [Operational Monitoring and Troubleshooting](#11-operational-monitoring-and-troubleshooting)
12. [Review and References](#12-review-and-references)

---

## 1. Containerization Fundamentals

Understand what containerization is and why it is used to package applications with their runtime dependencies.

Topics include:

- What a container image contains.
- Why repeatable application environments matter.
- Benefits and limitations of containerization.
- Containers compared with virtual machines.
- Core Docker terminology: Engine, CLI, Desktop, image, container, Dockerfile, registry, volume, network, and Compose.
- The image build and container run lifecycle.

The key distinction is that an **image** is the package used to create containers, while a **container** is an instance of that image.

## 2. Docker Architecture and Core Objects

Explore how the Docker client communicates with the Docker Engine API and how the daemon manages images, containers, networks, and volumes.

The section introduces common commands, including:

```powershell
docker version
docker info
docker images
docker ps
docker ps -a
docker pull IMAGE
docker build -t NAME .
docker run IMAGE
docker logs CONTAINER
docker stop CONTAINER
docker rm CONTAINER
docker rmi IMAGE
```

## 3. Docker Desktop on Windows

Prepare a Windows development machine for container-based work.

The notebook covers:

1. Windows and WSL 2 requirements.
2. Installing or updating WSL.
3. Installing Docker Desktop.
4. Starting Docker Desktop and verifying the installation.
5. Running the `hello-world` container.

Verification commands:

```powershell
wsl --version
docker version
docker compose version
docker run hello-world
```

The lesson uses Docker Desktop with the WSL 2 backend as the preferred starting point for the Windows classroom environment. System requirements and Docker subscription terms should be checked against the current official documentation before installation.

## 4. Preparing the FastAPI Application

Continue with the FastAPI model-serving application from the previous unit.

The notebook organizes the application using this structure:

```text
llm-serving/
│
├── app/
│   ├── __init__.py
│   └── main.py
│
├── requirements.txt
├── Dockerfile
├── .dockerignore
└── compose.yaml
```

The application configuration is externalized through environment variables rather than hard-coded deployment settings.

| Variable | Purpose |
|---|---|
| `OLLAMA_BASE_URL` | Address of the Ollama API |
| `OLLAMA_MODEL` | Model identifier used for inference |
| `OLLAMA_TIMEOUT` | Request timeout configuration |

The notebook prepares the FastAPI application, its dependencies, and the files needed for the Docker build.

## 5. Building a Docker Image

Learn how to turn the FastAPI application into a Docker image.

### Dockerfile

The notebook creates a Dockerfile based on `python:3.11-slim`. It sets the working directory, installs Python dependencies, copies the application code, exposes the API port, and defines the Uvicorn startup command.

### .dockerignore

The `.dockerignore` file excludes unnecessary files from the build context, including:

- Python cache files.
- Virtual environments.
- `.env` files.
- Git history.
- Jupyter checkpoints.
- Operating-system metadata files.

### Build and Inspect

```powershell
docker build -t llm-serving-api:1.0 .
docker images
```

The section also introduces image layers and build cache, including why dependency installation is placed before copying frequently changing application source code.

## 6. Running and Managing Containers

Run the FastAPI image as a container and connect it to an Ollama service running on the Windows host.

Example:

```powershell
docker run -d `
  --name llm-serving-api `
  -p 8000:8000 `
  -e OLLAMA_BASE_URL=http://host.docker.internal:11434 `
  -e OLLAMA_MODEL=qwen3:0.6b `
  llm-serving-api:1.0
```

The section explains:

- Port mapping and the `HOST_PORT:CONTAINER_PORT` format.
- Environment variables passed at container startup.
- The role of `host.docker.internal` in Docker Desktop.
- Inspecting container status and configuration.
- Reading application logs.
- Checking CPU and memory usage.
- Testing the API and its `/docs` and `/health` endpoints.
- Stopping, starting, restarting, and removing containers.

Useful commands:

```powershell
docker ps
docker ps -a
docker inspect llm-serving-api
docker logs llm-serving-api
docker stats llm-serving-api

docker stop llm-serving-api
docker start llm-serving-api
docker restart llm-serving-api
docker rm -f llm-serving-api
```

The API test sends a chat request to the containerized FastAPI application, which then communicates with Ollama.

## 7. Docker Compose and Service Networking

Move from a single-container command to a repeatable multi-service configuration.

Docker Compose defines application services, networks, volumes, environment variables, and startup relationships in a YAML file.

Two architectures are covered:

### Option A — FastAPI in Docker, Ollama on the Host

The API container connects to Ollama through:

```text
http://host.docker.internal:11434
```

Start and inspect the application:

```powershell
docker compose up --build -d
docker compose ps
docker compose logs -f api
docker compose down
```

### Option B — FastAPI and Ollama in Containers

The alternative Compose configuration runs both services as containers. The API reaches Ollama using the Compose service name:

```text
http://ollama:11434
```

The notebook demonstrates:

- Service names and container-to-container communication.
- Why `localhost` inside a container refers to that container itself.
- `host.docker.internal` for reaching a host service from Docker Desktop.
- `depends_on` and its startup-order limitation.
- Downloading a model into the Ollama container.
- Using a named volume to preserve downloaded model data.

The lesson also notes that `depends_on` alone does not guarantee that a dependency is ready to accept requests. Production configurations should include appropriate health checks and retry behaviour.

## 8. Persistent Storage and Configuration

Understand how to separate runtime configuration and persistent data from the container's writable layer.

### Environment Variables

The application reads settings such as the Ollama endpoint, model name, and timeout from environment variables. Credentials and secrets should not be placed directly in a Dockerfile or committed to source control.

### Storage Types

| Storage type | Description | Typical use |
|---|---|---|
| Named volume | Storage managed by Docker | Persistent model or application data |
| Bind mount | Maps a host path into a container | Local development and file sharing |
| Container writable layer | Exists with the container | Temporary runtime changes |

The Ollama Compose example uses a named volume mounted at `/root/.ollama`.

### Image Tags and Versioning

The notebook introduces explicit image tags such as:

```text
llm-serving-api:1.0
llm-serving-api:1.1
llm-serving-api:latest
```

Explicit version tags make deployed versions easier to identify and support controlled rollback. A release record should connect the application version, image tag or digest, dependency versions, and model identifier.

## 9. Observability Fundamentals

Learn how to understand an application's behaviour by examining the signals it produces at runtime.

### Logs, Metrics, and Traces

| Signal | What it records | Example question |
|---|---|---|
| Logs | Discrete events and messages | Why did this request fail? |
| Metrics | Numeric measurements over time | Is latency increasing? |
| Traces | The execution path across operations | Which operation caused the delay? |

The three signals complement one another. Metrics can reveal a performance change, traces can identify the slow operation, and logs can provide detailed error information.

### Important LLM Service Metrics

The notebook introduces operational metrics such as:

- Request count.
- Error rate.
- Request latency.
- Time to First Token (TTFT).
- Tokens per second.
- Prompt and completion token counts.
- Active requests.
- CPU and memory usage.
- Model load duration.

It also distinguishes operational monitoring from model-quality evaluation. A service can be available and fast while still generating poor or incorrect answers.

## 10. MLflow Tracing for an LLM Application

Instrument the Ollama model call to capture the execution of an LLM request.

### Trace Structure

A trace represents a request's execution path and may contain multiple spans:

```text
HTTP Request
    |
    +-- Request Validation
    |
    +-- Prompt Preparation
    |
    +-- Ollama API Call
    |
    +-- Response Parsing
    |
    +-- HTTP Response
```

### Configure MLflow

The notebook demonstrates starting a local MLflow tracking server:

```powershell
python -m pip install --upgrade mlflow
mlflow server --host 0.0.0.0 --port 5000
```

The tracking URI depends on where the application and tracking server run:

| Application and tracking server | Tracking URI |
|---|---|
| Both on the host | `http://127.0.0.1:5000` |
| API in Docker, MLflow on host | `http://host.docker.internal:5000` |
| Both in the same Compose project, service named `mlflow` | `http://mlflow:5000` |

### Instrument the Model Call

The notebook uses the `@mlflow.trace` decorator to instrument a custom Python function that calls the Ollama API through `requests`.

The example records model response information and metadata such as:

- Model identifier.
- Generated response.
- Prompt token count.
- Completion token count.
- Total inference duration.

After executing the instrumented function, inspect the Traces view in the MLflow UI.

### Trace Governance

Trace inputs and outputs may contain prompts, generated responses, personal information, or confidential business content. The notebook highlights the need to:

- Define which fields may be recorded.
- Avoid storing secrets.
- Redact sensitive information where appropriate.
- Restrict access to tracking services and artifacts.
- Define retention policies.
- Consider sampling when request volume is high.

### MLflow Runs vs. MLflow Traces

| MLflow Runs | MLflow Traces |
|---|---|
| Track experiments, parameters, metrics, and artifacts | Track execution of application requests |
| Commonly used during model development and evaluation | Commonly used to debug and observe LLM applications |
| Viewed in the experiment runs interface | Viewed in the traces interface |

Calling `mlflow.log_metric()` does not by itself create a trace. A trace is created by executing instrumented code, such as a function decorated with `@mlflow.trace`.

## 11. Operational Monitoring and Troubleshooting

The final technical section brings together service health, Docker troubleshooting, resource monitoring, reliability, and security.

### Health Checks

The example `/health` endpoint checks connectivity to the Ollama service. A successful response confirms connectivity to the Ollama base endpoint; it does not guarantee that the selected model is loaded, inference will succeed, or generated output is correct.

The notebook distinguishes:

- **Liveness:** Is the application process alive?
- **Readiness:** Is the application ready to receive traffic?
- **Dependency health:** Are required external services reachable?

### Common Docker Problems

The troubleshooting table maps symptoms to likely areas to inspect, including:

- Docker Engine not running.
- Image build failures.
- Containers exiting at startup.
- API port and host-binding problems.
- Incorrect Ollama URLs.
- Missing model tags.
- Non-persistent model downloads.
- Slow inference and resource pressure.
- Missing MLflow traces.

### Resource Monitoring

Use:

```powershell
docker stats
```

The command displays live CPU and memory usage for running containers. For this architecture, inspect both the API container and the Ollama runtime.

### Reliability and Security

The notebook introduces operational considerations such as restart policies, health checks, timeouts, retries, concurrency limits, resource limits, persistent storage, centralized logs, trace storage, image versioning, and rollback.

Security topics include trusted base images, avoiding unnecessary root privileges, secret handling, exposed ports, Docker daemon access, image and dependency scanning, least-privilege access, and careful handling of sensitive prompts and logs.

## 12. Review and References

The final review summarizes the core terminology and the end-to-end workflow:

1. Prepare the FastAPI application and dependencies.
2. Install and verify Docker Desktop.
3. Create a Dockerfile and `.dockerignore`.
4. Build the Docker image.
5. Run the API container and publish its port.
6. Connect the API to Ollama on the host.
7. Manage the application with Docker Compose.
8. Use volumes when model data must persist.
9. Inspect logs, container status, and resource usage.
10. Instrument the model call with MLflow Tracing.
11. Review traces and investigate operational issues.

---

## Environment and Tools

| Tool | Purpose |
|---|---|
| Python 3.11 | Runtime used by the example API image |
| FastAPI | HTTP API for model requests |
| Uvicorn | ASGI server used to run FastAPI |
| Docker Desktop | Container development environment on Windows |
| Docker Engine and CLI | Build and manage images and containers |
| WSL 2 | Linux environment used by the preferred Windows backend |
| Docker Compose | Define and manage multi-container services |
| Ollama | Local model runtime |
| Qwen3 (`qwen3:0.6b`) | Example model used by the serving workflow |
| MLflow | Tracking server and LLM tracing |
| PowerShell | Windows command-line examples |

## Prerequisites

Before starting the practical work, prepare:

- A supported Windows environment.
- Hardware virtualization enabled.
- WSL 2 installed and updated.
- Docker Desktop installed and running.
- Python available for the MLflow tracking-server steps.
- Ollama installed and running, unless using the alternative containerized Ollama configuration.
- The `qwen3:0.6b` model available in the Ollama runtime used by the API.
- The FastAPI model-serving application from the previous MLOps unit.

Docker Desktop and local model inference can require substantial system resources. The notebook's CPU-based demonstration does not require GPU passthrough. GPU availability inside Docker depends on the Windows, WSL, driver, and Docker configuration.

## Execution Notes

- The notebook is a Windows-oriented practical guide. PowerShell commands and Docker Desktop paths are used throughout.
- The main architecture containerizes FastAPI while Ollama runs on the Windows host. An alternative Compose configuration runs both FastAPI and Ollama in containers.
- The model weights are managed by Ollama and are not included in the FastAPI image.
- The local MLflow tracking server is used for the tracing demonstration. A production tracking service needs deliberate backend, artifact-storage, access-control, and persistence configuration.
- The notebook demonstrates observability through logs, resource inspection, and MLflow traces. It does not configure a full production metrics stack or a distributed tracing backend.
- The `requirements.txt` example lists dependencies without pinned versions. A production release should use tested and controlled dependency versions.
- The example `/health` endpoint checks Ollama connectivity; it is not a complete production readiness or model-quality check.
- `depends_on` controls Compose startup ordering but does not establish dependency readiness by itself.

## Recommended Study Approach

1. Review the architecture diagram and understand why the API and model runtime are separate.
2. Learn the difference between an image and a container before running Docker commands.
3. Verify WSL 2 and Docker Desktop before building the application.
4. Prepare the FastAPI project structure and inspect its environment-variable configuration.
5. Build the image and examine the build output and image layers.
6. Run the API container and test its endpoints.
7. Compare the host-Ollama and containerized-Ollama Compose architectures.
8. Inspect the role of named volumes in preserving model data.
9. Review logs, metrics, and traces as three complementary observability signals.
10. Run the MLflow tracing example and inspect the resulting trace.
11. Use the troubleshooting and security sections to review the operational boundaries of the application.

## Completion Checklist

- [ ] I can explain the difference between a Docker image and a container.
- [ ] I can distinguish containers from virtual machines.
- [ ] I can describe the Docker client and Docker Engine relationship.
- [ ] I can verify a Docker Desktop installation on Windows.
- [ ] I can prepare a FastAPI project for containerization.
- [ ] I can create a Dockerfile and `.dockerignore`.
- [ ] I can build and tag a Docker image.
- [ ] I can run, inspect, stop, restart, and remove a container.
- [ ] I understand port mapping and environment-variable configuration.
- [ ] I can explain the role of `host.docker.internal`.
- [ ] I can define and run a Docker Compose application.
- [ ] I understand service-name networking, named volumes, and bind mounts.
- [ ] I can distinguish logs, metrics, and traces.
- [ ] I can identify useful operational metrics for an LLM service.
- [ ] I can instrument an Ollama request using MLflow Tracing.
- [ ] I can inspect trace inputs, outputs, spans, and duration.
- [ ] I understand why trace data needs security and retention controls.
- [ ] I can identify common container, networking, and model-serving problems.

## Key Takeaways

- Containerization packages an application and its runtime dependencies into a repeatable image.
- Images are templates; containers are instances created from those images.
- Docker Compose makes multi-service configurations easier to define and reproduce.
- A container's `localhost` refers to itself; service names and `host.docker.internal` provide different networking paths.
- Named volumes preserve data beyond the lifecycle of an individual container.
- Separating the FastAPI service from Ollama allows the API and model runtime to be managed independently.
- Logs, metrics, and traces provide complementary views of application behaviour.
- MLflow Tracing captures the execution of an LLM request, including inputs, outputs, spans, and timing.
- Operational health does not guarantee model output quality.
- Container security, resource limits, persistence, and trace-data governance remain important in production.

## Technical References

- [Docker Desktop for Windows](https://docs.docker.com/desktop/setup/install/windows-install/)
- [Docker Get Started](https://docs.docker.com/get-started/)
- [Dockerfile Reference](https://docs.docker.com/reference/dockerfile/)
- [Docker Compose Documentation](https://docs.docker.com/compose/)
- [Docker Volumes](https://docs.docker.com/engine/storage/volumes/)
- [Ollama Documentation](https://ollama.com/)
- [FastAPI Documentation](https://fastapi.tiangolo.com/)
- [MLflow GenAI Tracing](https://mlflow.org/docs/latest/genai/tracing/)
- [MLflow Tracking Server](https://mlflow.org/docs/latest/ml/tracking/server/)
