# Data Science and AI Course

A structured, hands-on learning repository covering the foundations of Python and data analysis, machine learning, data engineering, deep learning, and the operational practices required to deploy and manage AI systems.

The material is organized into subject areas so learners can move from programming and data preparation to model development, modern data platforms, and model deployment. Lessons are supported by Jupyter notebooks, practical exercises, datasets, and learning references.

---

## Learning Path

The repository is organized into five main learning areas:

| Area | Focus | Main Outcome |
|---|---|---|
| [Python](./Python/) | Python programming and data analysis | Prepare, manipulate, explore, and visualize data |
| [Machine Learning](./Machine%20Learning/) | Supervised and unsupervised learning | Build, evaluate, and improve predictive models |
| [Data Engineering and Big Data](./Data%20Engineering%20and%20Big%20Data/) | SQL, data platforms, pipelines, Spark, Airflow, and Lakehouse | Build and coordinate reliable data workflows |
| [Deep Learning and NLP](./Deep%20Learning%20and%20NLP.md) | Neural networks and deep learning architectures | Understand foundational approaches for image, sequence, and generative tasks |
| [MLOps & Deployment](./MLOps%20%26%20Deployment/) | Experiment tracking, model serving, containers, and lifecycle management | Move models and AI applications towards managed deployment |

The recommended sequence is to complete Python first, then progress through Machine Learning and Data Engineering. Deep Learning builds on the programming and machine learning foundations. MLOps & Deployment introduces the operational practices used to manage models and AI applications.

## Repository Structure

```text
Data-Science-and-AI-Course/
│
├── Python/
│   ├── 01_Python_Environment_and_Programming_Fundamentals.ipynb
│   ├── 02_Python_Data_Structures.ipynb
│   ├── 03_Control_Flow_and_Iteration.ipynb
│   ├── 04_Functions_and_Modular_Programming.ipynb
│   ├── 05_Modules_Exceptions_and_File_Handling.ipynb
│   ├── 06_NumPy_and_Pandas_Fundamentals.ipynb
│   ├── 07_Pandas_for_Data_Manipulation.ipynb
│   ├── 08_Data_Visualization.ipynb
│   ├── 09_Data_Cleaning_and_EDA_Workflow.ipynb
│   └── README.md
│
├── Machine Learning/
│   ├── ML_01_First_Model_Professional.md
│   ├── ML_02_Model_Validation_Professional.md
│   ├── ...
│   ├── ML_16_Unsupervised_Learning_Clustering.md
│   ├── ML_14_Model_Selection_Regularization_Applied_ML_Workshop.ipynb
│   ├── melb_data.csv
│   └── README.md
│
├── Data Engineering and Big Data/
│   ├── DE_01_Database_Fundamentals_and_SQL_for_Data_Engineering.md
│   ├── DE_02_Data_Warehousing_and_Dimensional_Modeling.md
│   ├── DE_03_Python_Data_Ingestion_and_API_Integration.md
│   ├── DE_04_ETL_ELT_and_Incremental_Data_Pipelines.md
│   ├── DE_05_Apache_Spark_and_Big_Data_Fundamentals.md
│   ├── DE_06_Apache_Airflow_Workflow_Orchestration.md
│   ├── DE_07_Data_Lakehouse_and_Delta_Lake.md
│   ├── AdventureWorksDW2022.zip
│   └── README.md
│
├── Deep Learning and NLP.md
│
└── MLOps & Deployment/
    ├── MLOps_01_Fundamentals_and_MLflow_Professional.md
    ├── MLOps_02_Open_Weights_Models_and_Model_Serving.ipynb
    ├── MLOps_03_Docker_Containerization_and_Observability.ipynb
    ├── MLOps_04_Enterprise_Model_Deployment_and_Lifecycle.ipynb
    └── README.md
```

*The structure above highlights the main learning files. Supporting datasets and supplementary project resources are also included in the relevant folders.*

---

## 1. Python — Programming and Data Analysis

The Python section builds the programming skills needed for data science and AI. It starts with core language concepts and progresses to data manipulation, visualization, and exploratory data analysis.

**Learning sequence:**

1. Python Environment and Programming Fundamentals
2. Python Data Structures
3. Control Flow and Iteration
4. Functions and Modular Programming
5. Modules, Exceptions and File Handling
6. NumPy and Pandas Fundamentals
7. Pandas for Data Manipulation
8. Data Visualization
9. Data Cleaning and Exploratory Data Analysis

**Main tools:** Python, Jupyter Notebook, NumPy, Pandas, Matplotlib, and Seaborn.

**Section guide:** [Python README](./Python/README.md)

## 2. Machine Learning

The Machine Learning section follows a progression from building a first model to evaluating, improving, and applying a range of algorithms.

**Learning sequence:**

| Part | Topics |
|---|---|
| Fundamentals | First model, model validation, underfitting and overfitting, random forests |
| Data preparation and validation | Missing values, categorical variables, pipelines, cross-validation |
| Core algorithms | Regression, logistic regression, classification metrics, KNN, and SVM |
| Model optimization | Gradient boosting, XGBoost, model selection, and regularization |
| Feature preparation | Feature engineering and feature selection |
| Unsupervised learning | Clustering and pattern discovery |

The section includes lesson documents, a model-selection workshop notebook, and the Melbourne housing dataset used in the learning materials.

**Main tools:** Python, Pandas, NumPy, Scikit-learn, Matplotlib, Seaborn, and XGBoost.

**Section guide:** [Machine Learning README](./Machine%20Learning/README.md)

## 3. Data Engineering and Big Data

This section connects database skills, data modeling, ingestion, pipeline development, distributed processing, orchestration, and Lakehouse architecture. The learning path uses the AdventureWorks business scenario to connect the concepts to a consistent business context.

**Learning sequence:**

| Unit | Topic | Main Areas |
|---|---|---|
| DE 01 | Database Fundamentals and SQL | Relational databases, SQL querying, joins, CTEs, window functions, and data validation |
| DE 02 | Data Warehousing and Dimensional Modeling | OLTP vs OLAP, warehouse architecture, fact and dimension tables, star and snowflake schemas, and SCD |
| DE 03 | Python Data Ingestion and API Integration | CSV, JSON, REST APIs, request handling, data normalization, and source integration |
| DE 04 | ETL, ELT and Incremental Data Pipelines | Modular pipelines, full and incremental loads, watermarks, deduplication, and data validation |
| DE 05 | Apache Spark and Big Data Fundamentals | Big Data concepts, Spark architecture, PySpark DataFrames, transformations, joins, and Spark SQL |
| DE 06 | Apache Airflow Workflow Orchestration | DAGs, task dependencies, TaskFlow API, scheduling, retries, and monitoring |
| DE 07 | Data Lakehouse and Delta Lake | Delta tables, ACID transactions, schema management, MERGE, time travel, and Medallion Architecture |

**Main tools:** SQL Server, Python, Pandas, Requests, Apache Spark, PySpark, Apache Airflow, Parquet, and Delta Lake.

The folder also contains the `AdventureWorksDW2022.zip` database resource and supplementary learning projects. Its section README provides the detailed unit sequence and practical context.

**Section guide:** [Data Engineering and Big Data README](./Data%20Engineering%20and%20Big%20Data/README.md)

## 4. Deep Learning and NLP

The current Deep Learning learning guide focuses on the foundations of neural networks and introductory architectures.

**Topics include:**

- Neural network foundations: perceptrons, activation functions, and loss functions.
- How neural networks learn: backpropagation and gradient descent.
- Convolutional Neural Networks (CNNs).
- Recurrent Neural Networks (RNNs), LSTMs, and GRUs.
- Transfer learning.
- Generative models, including autoencoders and GANs.

The guide proposes practical project directions such as image classification, object detection or face recognition, sentiment analysis with recurrent networks, and image generation with GANs.

**Main tools identified in the guide:** TensorFlow, Keras, PyTorch, and OpenCV.

**Learning reference:** [Deep Learning and NLP guide](./Deep%20Learning%20and%20NLP.md) · [Deep Learning Miro Learning Map](https://miro.com/app/board/uXjVENZFMbQ=/)

The guide identifies NLP as a subsequent curriculum stage. The presence of NLP in the file name should not be taken to mean that a complete NLP lesson sequence is already included in this repository snapshot.

## 5. MLOps & Deployment

This section introduces the operational lifecycle of machine learning models and LLM-powered applications, from experiment tracking and model serving to containerization, observability, and enterprise deployment.

**Learning sequence:**

| Unit | Topic | Main Areas |
|---|---|---|
| 01 | MLOps Fundamentals and MLflow | MLOps lifecycle, experiment tracking, runs, metrics, artifacts, and model registry concepts |
| 02 | Open-Weights Models and Model Serving | Model hubs, model selection, quantization, Ollama, REST APIs, Python clients, and FastAPI |
| 03 | Docker, Containerization and Observability | Docker images and containers, Docker Compose, service networking, logs, metrics, traces, and MLflow Tracing |
| 04 | Enterprise Model Deployment and Lifecycle Management | Model-serving options, cloud deployment, Amazon Bedrock, SageMaker AI, release strategies, governance, and lifecycle management |

**Main tools and platforms:** Python, MLflow, Ollama, Qwen3, FastAPI, Docker, Docker Compose, Amazon Bedrock, Amazon SageMaker AI, vLLM, and SGLang.

Some exercises require local software and services, such as Ollama or Docker Desktop. Those activities should be completed in a suitable local environment rather than a standard hosted notebook runtime.

**Section guide:** [MLOps & Deployment README](./MLOps%20%26%20Deployment/README.md)

---

## Getting Started

### 1. Get the Repository

Clone the repository:

```bash
git clone https://github.com/YazeedAsmar/Data-Science-and-AI-Course.git
cd Data-Science-and-AI-Course
```

Alternatively, use **Code → Download ZIP** on GitHub and extract the archive.

### 2. Choose a Notebook Environment

The notebooks can be opened with:

- **Google Colab** — suitable for notebooks that use cloud-compatible dependencies and do not require access to local services.
- **Visual Studio Code** with the Jupyter extension.
- **JupyterLab** or Jupyter Notebook.

The required environment depends on the exercise. A notebook that interacts with a local database, local model server, or Docker engine may need to run on your own machine.

### 3. Install Python

Install a Python version compatible with the packages used in the selected notebook. Create a virtual environment for project work where possible, then install the dependencies required by that lesson.

There is no single dependency file at the repository root in this snapshot. Follow the installation instructions in the relevant notebook or section guide rather than installing every package at once.

### 4. Work Through the Material

- Start with the relevant section README.
- Follow the numbered learning sequence.
- Read the explanation before running each code cell.
- Run the examples and inspect the outputs.
- Complete the exercises before moving to the next lesson.
- Keep track of any environment-specific setup instructions.

---

## Datasets and Supporting Resources

The repository includes supporting data files for selected exercises, including:

- **AdventureWorksDW2022** — database backup archive included in the Data Engineering and Big Data folder.
- **Melbourne housing data** — CSV datasets included in the Machine Learning folder.
- **Orders sample data** — a text data file included in the Python folder.

Use the dataset associated with the relevant lesson. Check the notebook for the expected file name, path, schema, and setup instructions before loading a dataset.

Some lessons also refer to external Colab projects and learning resources. Those links are documented in the relevant section README or notebook.

---

## Learning Approach

The material is designed to be used actively:

1. **Understand the concept.** Read the lesson and identify the problem the technique solves.
2. **Run the example.** Execute the code and inspect intermediate results.
3. **Experiment.** Change inputs, parameters, or assumptions and observe the effect.
4. **Apply the technique.** Complete the exercise or project associated with the topic.
5. **Review the result.** Check correctness, model performance, data quality, or workflow behaviour.

For project work, document the problem, data source, approach, important decisions, results, and limitations.

## Prerequisites

The required background depends on the section:

- **Python:** no advanced programming background is assumed at the start.
- **Machine Learning:** Python and basic data manipulation are recommended.
- **Data Engineering:** Python and basic SQL knowledge are helpful; individual units introduce their own concepts.
- **Deep Learning:** Python, data manipulation, basic statistics, and supervised machine learning are recommended.
- **MLOps & Deployment:** familiarity with Python and basic machine learning workflows is recommended. Some exercises also require local development tools.

## Technology Stack

| Area | Technologies |
|---|---|
| Programming | Python |
| Notebooks | Jupyter Notebook, Google Colab |
| Data manipulation | NumPy, Pandas |
| Visualization | Matplotlib, Seaborn |
| Machine learning | Scikit-learn, XGBoost |
| Databases | SQL Server, SQL |
| Data ingestion | CSV, JSON, REST APIs, Requests |
| Big Data | Apache Spark, PySpark |
| Orchestration | Apache Airflow |
| Lakehouse | Parquet, Delta Lake |
| Deep Learning | TensorFlow, Keras, PyTorch |
| Computer Vision | OpenCV |
| Experiment tracking | MLflow |
| Model serving | Ollama, FastAPI |
| Containerization | Docker, Docker Compose |
| Cloud AI platforms | Amazon Bedrock, Amazon SageMaker AI |
| LLM inference | vLLM, SGLang |

---

## Notes

- The repository is organized by subject area. Each folder's README is the best starting point for its detailed lesson sequence.
- Notebooks may have different environment requirements. Check each lesson before choosing Colab or a local runtime.
- External services, model downloads, cloud resources, and managed platforms may have account, hardware, usage, or billing requirements.
- The Deep Learning guide includes suggested project directions; the exact datasets and implementation scope should be selected according to the available time and computing resources.
- The contents of this repository may evolve as lessons and supporting materials are updated.

---

**Course:** Data Science and AI  
**Repository:** Data-Science-and-AI-Course
