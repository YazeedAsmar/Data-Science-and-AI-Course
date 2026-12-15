# MLOps Fundamentals & Experiment Tracking

This notebook introduces the operational practices that support reliable machine learning development. It connects the machine learning lifecycle with experiment management and demonstrates how MLflow can be used to record, compare, and retrieve model experiments.

The notebook uses a traditional machine learning workflow to establish the foundations of MLOps before introducing the differences and shared practices between Traditional MLOps and LLMOps.

## Open in Google Colab

[![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/drive/1f1VC8Kzy4e-tQAJ70jVecuG0LWsHzFOr?usp=sharing)


You can also download the `.ipynb` file and run it in Jupyter Notebook, JupyterLab, or Visual Studio Code with the Jupyter extension.

## Learning Outcomes

By completing this notebook, you will be able to:

- Explain the purpose of MLOps and why it is needed in machine learning projects.
- Describe the main stages of the machine learning lifecycle.
- Distinguish Continuous Integration (CI), Continuous Delivery (CD), and Continuous Training (CT).
- Compare Traditional MLOps and LLMOps, including their shared engineering practices.
- Explain the role of MLflow in experiment tracking.
- Organize model development work using MLflow experiments and runs.
- Record model parameters, evaluation metrics, and artifacts.
- Compare experiment runs and interpret their results.
- Load a model that was previously logged with MLflow.
- Understand the purpose of a model registry in the model lifecycle.

## Notebook Contents

| Section | Coverage |
|---|---|
| **1. MLOps Fundamentals** | Why MLOps is needed, the machine learning lifecycle, moving from development to production, CI/CD/CT, and common operational challenges |
| **2. Traditional MLOps vs LLMOps** | Key differences, shared engineering practices, monitoring, and evaluation |
| **3. MLflow Experiment Tracking** | MLflow concepts and architecture, environment setup, dataset preparation, reusable training pipeline, experiment runs, parameter and metric logging, run comparison, artifacts, model loading, and an introduction to Model Registry |
| **4. Unit Summary** | Review of the main concepts |
| **5. Further Reading** | Additional technical references |

## Technologies

- Python
- Jupyter Notebook
- MLflow
- Scikit-learn
- Pandas
- NumPy

## Working Environment

The notebook is designed to run in Google Colab or a local Jupyter environment.

### Google Colab

1. Open the notebook using the **Open in Colab** badge above.
2. Connect to a runtime.
3. Execute the notebook cells in order.
4. Allow package installation cells to complete before continuing.

### Local Environment

Use Python with Jupyter Notebook, JupyterLab, or Visual Studio Code. Install the dependencies required by the notebook if they are not already available:

```bash
pip install mlflow scikit-learn pandas numpy
```

For a consistent result, execute the notebook from the first cell and follow the section order.

## MLflow Experiment Tracking

The practical section introduces the core MLflow tracking workflow:

1. Prepare the dataset and define a reusable training pipeline.
2. Create an MLflow experiment.
3. Train models under separate MLflow runs.
4. Log parameters and evaluation metrics.
5. Record model files and other relevant artifacts.
6. Compare runs to understand how configuration changes affect model performance.
7. Load a logged model for inference.
8. Review the role of Model Registry in managing model versions.

MLflow Tracking organizes related runs into experiments and records run metadata and artifacts, making model development easier to inspect and reproduce. See the [official MLflow Tracking documentation](https://mlflow.org/docs/latest/tracking/).

## Important Environment Note

When using Google Colab, MLflow can record experiment data even if the local MLflow UI is not directly accessible through the browser. The tracking results are still written by the notebook. For the UI-based review of runs, use a suitable local environment or follow the current MLflow guidance for exposing a tracking server in a hosted environment.

## Further Reading

- [MLflow Tracking Documentation](https://mlflow.org/docs/latest/tracking/)
- [MLflow Tracking Quickstart](https://mlflow.org/docs/latest/getting-started/intro-quickstart/)
- [MLflow Documentation](https://mlflow.org/docs/latest/)
- [Scikit-learn Documentation](https://scikit-learn.org/stable/)

---

**Maintainer:** [Yazeed Mohammad Alasmar](https://www.linkedin.com/in/yazeedalasmar/)  
**Portfolio:** [yazeedasmar.github.io/my_portofolio](https://yazeedasmar.github.io/my_portofolio/)
