# Data Engineering & Big Data — Data Science and AI Course

Welcome to the Data Engineering & Big Data section of the Data Science and AI Course.

This section contains practical Jupyter Notebooks designed to help students understand how modern data platforms are built, how data moves across different systems, and how to design reliable, scalable, and automated data processing workflows.

The learning path starts with database fundamentals and SQL, progresses through data ingestion and pipeline development, and introduces distributed data processing, workflow orchestration, and modern Lakehouse architectures.

The notebooks follow a progressive, hands-on learning approach, using the **AdventureWorks business scenario** to connect concepts with practical data engineering workflows.

---


## Table of Contents

### Part 1 — Database Fundamentals & Data Warehousing

1. [Database Fundamentals and SQL for Data Engineering](./DE_01_Database_Fundamentals_and_SQL_for_Data_Engineering.md)
2. [Data Warehousing and Dimensional Modeling](./DE_02_Data_Warehousing_and_Dimensional_Modeling.md)

#### Python & SQL Integration

A practical extension of the first two units, connecting database concepts, SQL querying, and Python-based data extraction through an applied business project.

- **Python Database Connectivity — SQL Server**
  - [Jupyter Notebook](./Python_Database_Connectivity_SQL_Server.ipynb)
  - [Open in Google Colab](https://colab.research.google.com/drive/1k8Bf4PDrEJXXkIUtVeV6bQQ_m2NwLOVu?usp=sharing)

- **Applied Project — Late Shipment Prediction**
  - [Instructor Solution Notebook](./Late_Shipment_Prediction_AdventureWorksDW2022_Instructor_Solution.ipynb)
  - [Open in Google Colab](https://colab.research.google.com/drive/1NnibgWSp2CA_6ZF3pdc6Vv1F6L-rp-1Q?usp=sharing)

### Part 2 — Data Ingestion & Pipeline Development

3. [Python Data Ingestion and API Integration](./DE_03_Python_Data_Ingestion_and_API_Integration.ipynb)
4. [ETL, ELT and Incremental Data Pipelines](./DE_04_ETL_ELT_and_Incremental_Data_Pipelines.ipynb)

### Part 3 — Big Data & Distributed Processing

5. [Apache Spark and Big Data Fundamentals](./DE_05_Apache_Spark_and_Big_Data_Fundamentals.ipynb)

### Part 4 — Workflow Orchestration & Modern Data Platforms

6. [Apache Airflow Workflow Orchestration](./DE_06_Apache_Airflow_Workflow_Orchestration.ipynb)
7. [Data Lakehouse and Delta Lake](./DE_07_Data_Lakehouse_and_Delta_Lake.ipynb)


### Part 2 — Data Ingestion & Pipeline Development

3. [Python Data Ingestion and API Integration](./DE_03_Python_Data_Ingestion_and_API_Integration.ipynb)
4. [ETL, ELT and Incremental Data Pipelines](./DE_04_ETL_ELT_and_Incremental_Data_Pipelines.ipynb)

### Part 3 — Big Data & Distributed Processing

5. [Apache Spark and Big Data Fundamentals](./DE_05_Apache_Spark_and_Big_Data_Fundamentals.ipynb)

### Part 4 — Workflow Orchestration & Modern Data Platforms

6. [Apache Airflow Workflow Orchestration](./DE_06_Apache_Airflow_Workflow_Orchestration.ipynb)
7. [Data Lakehouse and Delta Lake](./DE_07_Data_Lakehouse_and_Delta_Lake.ipynb)

---

## Learning Path

### DE 01 — Database Fundamentals and SQL for Data Engineering

Learn how relational databases store, organize, and provide access to data, and develop the SQL skills required to extract, analyze, validate, and prepare data for downstream data engineering workflows.

**Topics Covered:**

- Relational Database Fundamentals
- SQL Querying and Data Filtering
- SQL Expressions and Functions
- Aggregations and Grouped Analysis
- Joining Fact and Dimension Tables
- Subqueries and Common Table Expressions (CTEs)
- Window Functions
- Business Logic Using CASE
- Data Quality and SQL Validation
- Data Extraction for Data Engineering

**Practical Application:**

Develop analytical SQL queries and prepare structured data extracts using the AdventureWorks business scenario.

---

### DE 02 — Data Warehousing and Dimensional Modeling

Understand how analytical data platforms are designed and how business data is structured to support reporting, analytics, and decision-making.

**Topics Covered:**

- Operational Databases vs Analytical Databases
- OLTP vs OLAP
- Data Warehouse Architecture
- Dimensional Modeling
- Business Processes and Grain
- Fact Tables and Measures
- Dimension Tables and Keys
- Star Schema and Snowflake Schema
- Date Dimensions and Role-Playing Dimensions
- Slowly Changing Dimensions (SCD)
- Data Model Validation

**Practical Application:**

Analyze an existing dimensional model and design an analytical data model for a business process.

---

### DE 03 — Python Data Ingestion and API Integration

Learn how to collect data from different sources using Python and prepare it for further processing and integration.

**Topics Covered:**

- Data Ingestion Fundamentals
- Batch and Streaming Ingestion Concepts
- File-Based Data Ingestion
- CSV and JSON Processing
- Nested JSON Normalization
- REST API Fundamentals
- HTTP Methods and Status Codes
- API Authentication
- Request Handling and Error Management
- Pagination
- Rate Limits and Responsible API Consumption
- Data Integration Across Multiple Sources
- Extraction Metadata and Data Validation

**Tools and Technologies:**

Python, Pandas, Requests, CSV, JSON, REST APIs

**Practical Application:**

Build a multi-source ingestion workflow that extracts, integrates, validates, and stores business data.

---

### DE 04 — ETL, ELT and Incremental Data Pipelines

Learn how to transform individual data extraction and transformation operations into reliable, reusable, and maintainable data pipelines.

**Topics Covered:**

- Data Pipeline Fundamentals
- ETL vs ELT Architectures
- Modular Pipeline Design
- Extract, Transform, Validate, and Load Components
- Full Load Strategies
- Incremental Data Loading
- Watermarks and Change Detection
- Deduplication
- Idempotent Data Loading
- Upsert Operations
- Late-Arriving Data
- Lookback Windows
- Data Validation and Rejected Records
- Logging and Run Metadata
- Failure Handling and Retry Strategies

**Practical Application:**

Build an incremental data pipeline that handles new records, updates, duplicates, late-arriving data, validation failures, and repeated executions safely.

---

### DE 05 — Apache Spark and Big Data Fundamentals

Understand the challenges associated with processing large datasets and learn how distributed computing enables scalable data processing.

**Topics Covered:**

- Big Data Fundamentals
- The Five Vs of Big Data
- Vertical vs Horizontal Scaling
- Distributed Computing and Parallelism
- Pandas vs PySpark
- Apache Spark Fundamentals
- Spark Architecture
- Driver, Executors, Jobs, Stages, and Tasks
- SparkSession
- PySpark DataFrames
- DataFrame Transformations and Actions
- Lazy Evaluation
- Data Cleaning and Aggregations
- DataFrame Joins
- Spark SQL
- Partitions and Repartitioning
- Shuffles and Execution Plans
- Caching and Persistence
- CSV and Parquet
- Partitioned Data Storage

**Tools and Technologies:**

Apache Spark, PySpark, Spark SQL, Pandas, Parquet

**Practical Application:**

Build a distributed data processing workflow that cleans, transforms, validates, aggregates, and stores business data using Apache Spark.

---

### DE 06 — Apache Airflow Workflow Orchestration

Learn how to orchestrate data pipelines, manage task dependencies, schedule workflows, and monitor pipeline execution.

**Topics Covered:**

- Workflow Orchestration Fundamentals
- Processing vs Orchestration vs Automation
- Apache Airflow Architecture
- DAGs and Tasks
- Task Dependencies
- Sequential and Parallel Execution
- Airflow TaskFlow API
- Workflow Scheduling
- Logical Dates and Data Intervals
- Retries and Timeouts
- Failure Handling
- Idempotency
- XCom
- Parameters, Variables, and Connections
- Operators and Sensors
- Monitoring and Logging
- DAG Testing and Deployment

**Tools and Technologies:**

Apache Airflow, Python, DAGs, TaskFlow API

**Practical Application:**

Design and orchestrate a multi-task data workflow that executes business data processing tasks, manages dependencies, and handles execution failures.

---

### DE 07 — Data Lakehouse and Delta Lake

Explore modern data platform architectures and understand how Lakehouse technologies combine the flexibility of data lakes with the reliability and management capabilities of data warehouses.

**Topics Covered:**

- Modern Data Platform Fundamentals
- Data Lake vs Data Warehouse vs Lakehouse
- Lakehouse Architecture
- File Formats and Table Formats
- Apache Parquet
- Delta Lake Fundamentals
- ACID Transactions
- Delta Tables
- Schema Enforcement
- Schema Evolution
- Update and Delete Operations
- MERGE and Upsert
- Table History
- Time Travel
- Retention and VACUUM
- Medallion Architecture
- Bronze, Silver, and Gold Layers
- Data Quality Across Pipeline Layers

**Tools and Technologies:**

Apache Spark, PySpark, Delta Lake, Parquet, Spark SQL

**Practical Application:**

Build a complete Lakehouse processing workflow that ingests source data, creates Bronze, Silver, and Gold layers, validates datasets, and performs analytical queries using Delta Lake.

---

## Learning Objectives

By the end of this section, students should be able to:

- Understand relational databases and write analytical SQL queries.
- Extract and prepare data from different sources.
- Understand data warehouse architecture and dimensional modeling.
- Design Fact Tables, Dimension Tables, and analytical schemas.
- Integrate data from files, databases, and REST APIs.
- Build modular ETL and ELT pipelines.
- Implement full and incremental data loading strategies.
- Handle data quality issues, duplicates, late-arriving records, and failures.
- Understand Big Data challenges and distributed computing concepts.
- Process large datasets using Apache Spark and PySpark.
- Apply transformations, aggregations, joins, and Spark SQL.
- Understand data partitioning, shuffling, and execution plans.
- Orchestrate workflows using Apache Airflow.
- Build DAGs with dependencies, schedules, retries, and monitoring.
- Understand modern Lakehouse architectures.
- Work with Delta Lake tables and transactional data operations.
- Implement the Medallion Architecture using Bronze, Silver, and Gold layers.
- Develop end-to-end data engineering workflows using industry-relevant technologies.

---

## Tools and Technologies

| Category | Tools and Technologies |
|---|---|
| Database & SQL | SQL Server, SQL |
| Programming | Python |
| Data Manipulation | Pandas |
| Data Ingestion | CSV, JSON, REST APIs, Requests |
| Data Pipelines | ETL, ELT, Incremental Loading |
| Big Data Processing | Apache Spark, PySpark |
| Workflow Orchestration | Apache Airflow |
| Data Storage | CSV, Parquet |
| Lakehouse | Delta Lake |
| Data Architecture | Data Warehouse, Data Lake, Lakehouse |
| Data Modeling | Star Schema, Snowflake Schema, Fact & Dimension Tables |
| Data Quality | Validation, Reconciliation, Deduplication |

---

## Business Scenario

Throughout this section, students work with the **AdventureWorks business scenario** to understand how data engineering concepts can be applied to a realistic business environment.

The scenario gradually evolves from querying business databases to designing analytical models, ingesting data, building data pipelines, processing data at scale, orchestrating workflows, and developing a modern Lakehouse architecture.

This approach connects individual technologies into a complete data engineering workflow rather than treating them as isolated tools.

---

## How to Use This Repository

- Start with **DE 01** and follow the recommended learning sequence.
- Complete each notebook before moving to the next unit.
- Review the explanations, code examples, and practical exercises.
- Run the code and experiment with the examples.
- Complete the practical challenges to reinforce your understanding.
- Use the AdventureWorks scenario to connect concepts across different units.
- Open the notebooks directly on GitHub to review the content.
- For hands-on practice, download the notebooks or open them in Google Colab when the notebook environment supports the required tools.
- Review the technical references provided at the end of each notebook for further learning.

---

## Recommended Learning Sequence

The units are designed to build upon each other:

**Database Fundamentals → Data Warehousing → Data Ingestion → Data Pipelines → Distributed Processing → Workflow Orchestration → Lakehouse Architecture**

Students are encouraged to complete the units sequentially because each stage introduces concepts and practices that support the next stage.

---

## Practical Projects and Challenges

Throughout the learning path, students will work on practical tasks such as:

- Developing analytical SQL queries.
- Validating database structures and data quality.
- Designing dimensional data models.
- Extracting data from files and APIs.
- Integrating multiple business data sources.
- Building modular ETL pipelines.
- Implementing incremental data loading.
- Handling duplicates and late-arriving data.
- Processing large datasets using Apache Spark.
- Building Spark-based analytical workflows.
- Designing and implementing Airflow DAGs.
- Orchestrating automated data processing workflows.
- Building Bronze, Silver, and Gold data layers.
- Implementing a Lakehouse workflow using Delta Lake.

---

## Course Information

**Course:** Data Science and AI  
**Section:** Data Engineering & Big Data  
**Learning Format:** Practical Jupyter Notebooks and Applied Workshops  
**Learning Approach:** Conceptual Learning, Hands-on Practice, and Business-Oriented Projects

---

*The objective of this section is to develop practical data engineering skills and provide students with a strong foundation for building scalable, reliable, and maintainable data systems.*
