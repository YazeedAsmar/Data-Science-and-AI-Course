# MLOps & LLMOps: Model Operations and Deployment

A practical learning resource covering the operational lifecycle of machine learning models and LLM-powered applications — from experiment tracking and local model serving to containerization, observability, and enterprise deployment.

The repository is organized as four Jupyter Notebooks. Each notebook builds on the concepts and implementation patterns introduced in the previous one.

## Learning Path

| Notebook | Topic | Main Areas |
|---|---|---|
| **01** | MLOps Fundamentals & MLflow | MLOps lifecycle, Traditional MLOps vs. LLMOps, experiment tracking, runs, metrics, artifacts, model loading, and model registry concepts |
| **02** | Open-Weights Models & Model Serving | Model hubs and model cards, model selection, quantization, Ollama, REST API integration, Python client development, and FastAPI |
| **03** | Docker, Containerization & LLM Observability | Docker fundamentals, Docker Desktop on Windows, Dockerfiles, images and containers, Docker Compose, service networking, logs, metrics, traces, and MLflow Tracing |
| **04** | Enterprise Model Deployment & Lifecycle Management | Amazon Ergo-1.0 case study, Mixture-of-Experts, infrastructure planning, managed inference vs. self-hosting, Amazon Bedrock, SageMaker AI, cloud architecture, release strategies, governance, monitoring, and model lifecycle management |

## Repository Structure

```text
.
├── MLOps_01_Fundamentals_and_MLflow_Professional.ipynb
├── MLOps_02_Open_Weights_Models_and_Model_Serving.ipynb
├── MLOps_03_Docker_Containerization_and_Observability.ipynb
├── MLOps_04_Enterprise_Model_Deployment_and_Lifecycle.ipynb
└── README.md
```

## What You Will Learn

By working through the notebooks, you will develop an understanding of how machine learning and LLM applications move beyond experimentation into managed services.

- Explain the machine learning lifecycle and the role of MLOps.
- Distinguish traditional machine learning operations from LLMOps.
- Track experiments and compare model runs with MLflow.
- Understand pretrained and open-weights models and evaluate model requirements.
- Run a local model with Ollama and interact with it through its REST API.
- Build a Python application and expose model functionality through FastAPI.
- Package an application into a Docker image and run it as a container.
- Understand multi-container applications and service communication with Docker Compose.
- Identify operational signals using logs, metrics, and traces.
- Explain enterprise model-serving patterns, cloud deployment options, and model lifecycle controls.

## Tools and Technologies

The notebooks introduce and use the following tools and platforms:

- **Python** and Jupyter Notebook
- **MLflow** for experiment tracking and tracing
- **Ollama** for local open-weights model execution
- **Qwen3** as the lightweight model used in the local serving workflow
- **FastAPI** for building model-serving APIs
- **Docker Desktop** and **Docker Compose** for containerization
- **Amazon Bedrock** and **Amazon SageMaker AI** for enterprise deployment concepts
- **vLLM** and **SGLang** as examples of LLM inference and serving frameworks

## Getting Started

### 1. Clone or Download the Repository

```bash
git clone <repository-url>
cd <repository-folder>
```

Alternatively, download the repository as a ZIP file from GitHub and extract it locally.

### 2. Choose a Notebook Environment

You can open the notebooks using:

- **Visual Studio Code** with the Jupyter extension.
- **JupyterLab** or the classic Jupyter Notebook interface.
- **Google Colab** for notebook sections that do not require access to local services.

Some exercises interact with software running on the local machine. These sections should be completed in a local environment rather than a hosted notebook runtime.

### 3. Prepare the Local Environment

For the local model-serving workflow in Notebook 02:

1. Install Python.
2. Install Ollama for Windows from the [official Ollama website](https://ollama.com/download).
3. Open a terminal and download the model:

   ```bash
   ollama pull qwen3:0.6b
   ```

4. Start an interactive session when needed:

   ```bash
   ollama run qwen3:0.6b
   ```

The notebook introduces the REST API and Python integration workflow. Other model options may be used, subject to available memory, compute resources, and model compatibility.

### 4. Prepare Docker

Notebook 03 uses Docker to package and run the FastAPI application.

On Windows:

1. Review the system requirements for [Docker Desktop](https://docs.docker.com/desktop/setup/install/windows-install/).
2. Install and configure WSL 2 if required by your system.
3. Install Docker Desktop.
4. Start Docker Desktop and verify that the Docker CLI is available:

   ```bash
   docker --version
   docker compose version
   ```

Docker-based exercises require access to a local Docker engine. They cannot be run directly inside a standard hosted Google Colab runtime.

### 5. Work Through the Notebooks in Order

Start with Notebook 01 and continue sequentially. Later notebooks reuse the architecture and terminology introduced earlier.

## Environment and Execution Notes

- The local serving example uses `qwen3:0.6b` to keep the initial model workflow manageable on a typical development machine. Larger models require additional resources.
- Ollama must be running before an application configured to call its local API can send inference requests.
- Docker exercises require Docker Desktop to be installed and running on the host machine.
- The Amazon Bedrock code example in Notebook 04 requires an AWS account, suitable model access, valid AWS credentials, and the required IAM permissions. Review AWS pricing and model availability before making requests.
- Notebook 04 also discusses self-hosted enterprise inference. Running a large model such as Amazon Ergo-1.0 requires infrastructure sized for the specific model release and serving configuration; it is not part of the lightweight local Ollama workflow.
- Cloud services, model availability, installation steps, and pricing can change. Consult the official documentation linked in the relevant notebook before implementation.

## Recommended Workflow

1. Read each section and review the architecture diagrams.
2. Run code cells in sequence where the required environment is available.
3. Inspect API responses, MLflow records, Docker images, containers, and traces rather than treating successful execution as the only outcome.
4. Compare the deployment choices and operational trade-offs discussed in Notebook 04.
5. Keep credentials, API keys, and other secrets out of notebooks and source control.

## Official Documentation

- [MLflow Documentation](https://mlflow.org/docs/latest/)
- [Ollama Documentation](https://docs.ollama.com/)
- [FastAPI Documentation](https://fastapi.tiangolo.com/)
- [Docker Documentation](https://docs.docker.com/)
- [Docker Desktop for Windows](https://docs.docker.com/desktop/setup/install/windows-install/)
- [Amazon Bedrock Documentation](https://docs.aws.amazon.com/bedrock/)
- [Amazon SageMaker AI Documentation](https://docs.aws.amazon.com/sagemaker/)
- [vLLM Documentation](https://docs.vllm.ai/)
- [SGLang Documentation](https://docs.sglang.ai/)

## Intended Use

This repository is a structured technical learning resource for understanding MLOps, LLMOps, model serving, containerization, observability, and enterprise deployment patterns. The notebooks combine conceptual explanations, architecture discussions, and practical workflows where the required local or cloud environment is available.

---

**Maintainer:** [Yazeed Mohammad Alasmar](https://www.linkedin.com/in/yazeedalasmar/)  
**Portfolio:** [yazeedasmar.github.io/my_portofolio](https://yazeedasmar.github.io/my_portofolio/)
