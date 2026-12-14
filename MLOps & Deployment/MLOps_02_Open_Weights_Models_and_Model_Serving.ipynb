# Open-Weights Models and Model Serving

This notebook explores how pretrained open-weights models can be selected, run, and integrated into Python applications. It develops a complete model-serving workflow using **Ollama**, **Qwen3**, and **FastAPI**.

The implementation separates the model runtime from the application API. Ollama manages the model and performs inference, while FastAPI exposes a structured HTTP interface that client applications can use.

## Open in Google Colab

[![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/drive/1nYFSS8CXYErWv8-O5tyR43mgga8UYJ-3?usp=sharing)

You can also download the notebook and run it locally using Jupyter Notebook, JupyterLab, or Visual Studio Code with the Jupyter extension.

## Learning Outcomes

By completing this notebook, you will be able to:

- Explain the difference between pretrained models, open-weight models, and model-serving runtimes.
- Review model repositories, model cards, licenses, and deployment requirements.
- Evaluate model size, quantization, context length, and hardware requirements.
- Install and verify Ollama on Windows.
- Download, inspect, run, and manage models using the Ollama CLI.
- Send inference requests through the Ollama REST API.
- Build a reusable Python client for model interaction.
- Create a FastAPI application that exposes model inference through HTTP endpoints.
- Validate API requests and handle common runtime errors.
- Explain the roles of the client, API layer, inference runtime, and model in a serving architecture.

## Notebook Contents

| Section | Coverage |
|---|---|
| **1. Open-Weights Models Ecosystem** | Pretrained models, open weights, model cards, licenses, model files, tokenizers, and inference runtimes |
| **2. Model Selection and Acquisition** | Task fit, model size, parameters, quantization, context length, hardware requirements, and model selection |
| **3. Ollama Installation and Model Management** | Installing Ollama on Windows, verifying the service, pulling models, listing and inspecting local models, running models, and alternative model choices |
| **4. Ollama REST API** | API endpoints, chat requests, response structure, generation options, and request error handling |
| **5. Python Integration** | Sending requests from Python, building a reusable client, and working with conversation messages |
| **6. FastAPI Model Serving** | API design, request and response schemas, FastAPI implementation, running the server, interactive API documentation, health checks, and request validation |
| **7. Testing and Operating the Service** | End-to-end request flow, environment-based configuration, troubleshooting, security, and deployment considerations |
| **8. Review** | Key concepts, end-to-end workflow, and further reading |

## Application Architecture

The application developed in this notebook follows this request path:

```text
Client Application
       |
       | HTTP Request
       v
FastAPI Application
       |
       | Request validation and application logic
       v
Ollama REST API
       |
       | Model inference
       v
Qwen3 Model
       |
       | Generated response
       v
Ollama -> FastAPI -> Client
```

Each component has a distinct responsibility:

| Component | Responsibility |
|---|---|
| Client | Sends a request and receives the result |
| FastAPI | Defines application endpoints and validates incoming data |
| Ollama | Loads and runs the model and exposes inference endpoints |
| Qwen3 | Generates a response from the supplied messages |

FastAPI does not contain the model weights. Ollama manages model execution, while FastAPI provides an application interface for other systems.

## Technologies

- Python
- Ollama
- Qwen3
- REST APIs
- FastAPI
- Pydantic
- Uvicorn
- `requests`
- Jupyter Notebook / Google Colab

## Getting Started

### 1. Open the Notebook

Use the **Open in Colab** badge above, or download the `.ipynb` file and open it in a local Jupyter environment.

### 2. Install Ollama on Windows

1. Visit the [official Ollama download page](https://ollama.com/download).
2. Download and run the Windows installer.
3. Open a new PowerShell window.
4. Verify the installation:

   ```powershell
   ollama --version
   ```

Ollama normally runs as a background service. Its local API is available at:

```text
http://localhost:11434
```

### 3. Download the Model

The notebook uses `qwen3:0.6b` as its default local model:

```powershell
ollama pull qwen3:0.6b
```

Start an interactive session:

```powershell
ollama run qwen3:0.6b
```

To view downloaded models:

```powershell
ollama list
```

The notebook also discusses alternative model sizes. Select a model according to the available memory, compute resources, and application requirements.

### 4. Prepare the Python Environment

For a local environment, install the packages used by the application:

```bash
pip install requests fastapi uvicorn pydantic
```

Run the notebook cells in order. When starting the FastAPI application, execute the server command from the directory that contains the application file.

### 5. Test the FastAPI Service

The notebook creates the following endpoints:

| Method | Endpoint | Purpose |
|---|---|---|
| `GET` | `/` | Returns basic service information |
| `GET` | `/health` | Checks whether the application can reach Ollama |
| `POST` | `/chat` | Sends a message to the selected model |

After starting the API, open the interactive documentation at:

```text
http://127.0.0.1:8000/docs
```

The `/health` endpoint checks service connectivity. A successful health response does not by itself guarantee model quality or successful completion of every inference request.

## Execution Environment

The notebook can be opened in Google Colab, but the Ollama and FastAPI workflow is designed around services running on the same host or on reachable network addresses.

A standard Colab runtime cannot directly access Ollama running on your Windows computer through `localhost`. For the complete end-to-end workflow, use a local Windows environment with Ollama installed and running. In Colab, conceptual explanations and independent Python sections can still be reviewed, while service-integration cells require a reachable Ollama API endpoint.

## Configuration

The FastAPI application supports configuration through environment variables:

| Variable | Default | Purpose |
|---|---|---|
| `OLLAMA_BASE_URL` | `http://localhost:11434` | Ollama service address |
| `OLLAMA_MODEL` | `qwen3:0.6b` | Model selected for inference |
| `OLLAMA_TIMEOUT` | `180` | Maximum wait time for a model request |

Example PowerShell configuration:

```powershell
$env:OLLAMA_MODEL = "qwen3:1.7b"
$env:OLLAMA_TIMEOUT = "240"
```

Restart the FastAPI process after changing environment variables.

## Troubleshooting

| Issue | What to check |
|---|---|
| `ollama` is not recognized | Confirm installation, open a new terminal, and check PATH |
| Connection refused on port `11434` | Confirm that the Ollama service is running and the URL is correct |
| Model not found | Run `ollama list` and verify the model tag |
| Model responds slowly | Check available memory, model size, context length, and other running processes |
| FastAPI command fails | Confirm that Uvicorn is installed in the active Python environment |
| `ModuleNotFoundError: main` | Run Uvicorn from the directory containing `main.py` |
| Port `8000` is already in use | Stop the process using the port or select another port |
| API returns `503` | Check the Ollama service address and availability |
| API returns `504` | Review the timeout, model size, and request length |

When troubleshooting, identify which component is failing: the client, FastAPI, Ollama, or the model.

## Further Reading

- [Ollama — Download](https://ollama.com/download)
- [Ollama — Quickstart](https://docs.ollama.com/quickstart)
- [Ollama — API Documentation](https://docs.ollama.com/api)
- [Ollama — Qwen3 Model Library](https://ollama.com/library/qwen3)
- [Hugging Face — Model Cards](https://huggingface.co/docs/hub/model-cards)
- [FastAPI — First Steps](https://fastapi.tiangolo.com/tutorial/first-steps/)
- [FastAPI — Request Body](https://fastapi.tiangolo.com/tutorial/body/)

---

**Maintainer:** [Yazeed Mohammad Alasmar](https://www.linkedin.com/in/yazeedalasmar/)  
**Portfolio:** [yazeedasmar.github.io/my_portofolio](https://yazeedasmar.github.io/my_portofolio/)
