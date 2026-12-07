# DE 05 — Apache Spark & Big Data Fundamentals

[![Open in Google Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/drive/1xDaJsew7hAQcnOd0e5ztOgyyFabmUKH6?usp=sharing)

**Stage 3: Data Engineering & Big Data | Data Science & AI Program**

---

## Overview

This unit introduces Big Data concepts and Apache Spark as a processing engine for structured data workloads. Building on the SQL, data warehousing, ingestion, and ETL/ELT concepts from the previous units, learners move from single-machine data analysis with tools such as Pandas to the Spark DataFrame API and Spark SQL.

Using an AdventureWorks-style sales scenario, the notebook demonstrates how to create and inspect PySpark DataFrames, apply transformations and actions, clean data, aggregate results, join datasets, query temporary views with SQL, inspect partitions and execution plans, and write data to CSV.

**Important environment distinction:** The notebook runs Spark in `local[*]` mode inside Google Colab. This is a convenient learning environment for Spark APIs and execution concepts, but it is not a multi-node cluster or a production distributed deployment.

## Business Context — Adventure Works

Adventure Works processes sales, customer, product, and operational data. As analytical workloads grow, a single-machine approach may become limited by available CPU, memory, processing time, or concurrency.

This unit introduces distributed processing concepts and demonstrates Spark workflows using small, controlled AdventureWorks-style datasets. The practical records are created in the notebook for learning purposes; they should not be interpreted as a direct extraction from the AdventureWorksDW2022 database.

## Learning Outcomes

By the end of this unit, you should be able to:

- Explain Big Data characteristics and why distributed processing can be useful.
- Distinguish vertical scaling from horizontal scaling.
- Describe Apache Spark components and its execution model.
- Initialize a Spark application using `SparkSession`.
- Create PySpark DataFrames with explicit schemas.
- Read, inspect, and work with structured datasets using PySpark.
- Distinguish DataFrame transformations from actions.
- Explain lazy evaluation.
- Clean missing values and duplicate records using defined rules.
- Aggregate and join datasets while checking key relationships and row counts.
- Query DataFrames using Spark SQL.
- Explain partitions, shuffles, repartitioning, and coalescing.
- Inspect execution plans and recognize common execution operations.
- Write Spark DataFrames to a storage format and read the output back.

The notebook's learning outcomes also mention caching and persistence, CSV-versus-Parquet comparison, and a complete applied workflow. These topics are not developed as full practical sections in the supplied notebook version; see **Coverage Notes** below.

---

## Notebook Roadmap — Content Present in the Supplied Notebook

| Section | Topic | Main concepts |
|---|---|---|
| 1 | Big Data Fundamentals | Big Data definition, Five Vs, structured/semi-structured/unstructured data |
| 2 | Why Distributed Data Processing? | Vertical and horizontal scaling, parallelism, Pandas vs PySpark |
| 3 | Introduction to Apache Spark | Spark overview and major components |
| 4 | Spark Architecture | Driver, executors, cluster manager, logical and physical execution flow, local mode |
| 5 | Set Up PySpark in a Cloud Notebook | Colab setup, PySpark installation, runtime verification, SparkSession |
| 6 | SparkSession and DataFrame Fundamentals | Explicit schemas, DataFrame creation, inspection, Pandas-to-Spark conversion |
| 7 | DataFrame Transformations and Actions | Transformations, actions, lazy evaluation, explain, derived columns |
| 8 | Data Cleaning, Aggregations, and Joins | Missing values, duplicate removal, aggregations, DataFrame joins |
| 9 | Spark SQL | Temporary views, SQL aggregation, SQL joins |
| 10 | Partitions, Shuffles, and Execution Plans | Partition counts, repartition, coalesce, explain plans |
| 11 | Data Sources and Storage Formats | CSV writing, reading, and round-trip inspection |

The notebook Table of Contents also lists an AdventureWorks Applied Workshop and Practical Challenge. These are not present as completed sections in the supplied file.

## 1. Big Data Fundamentals

### What is Big Data?

Big Data refers to datasets whose scale, speed, diversity, or complexity creates challenges for traditional data management and processing approaches. It is not defined only by file size.

### The Five Vs

| Dimension | Meaning | Example |
|---|---|---|
| Volume | Amount of data | Billions of transaction records |
| Velocity | Speed of data generation or processing | Live payment events |
| Variety | Different data formats and structures | Tables, JSON, logs, images |
| Veracity | Data quality and reliability | Duplicate or inconsistent events |
| Value | Business benefit obtained from data | Better demand forecasting |

The notebook also distinguishes structured, semi-structured, and unstructured data. It emphasizes that Big Data does not automatically mean Spark: a single-machine tool may remain the better choice when the data and workload fit its resources.

## 2. Why Distributed Data Processing?

### Vertical vs Horizontal Scaling

- **Vertical scaling:** increase the resources of one machine, such as CPU, RAM, or storage.
- **Horizontal scaling:** distribute processing across multiple machines.

Horizontal scaling can increase aggregate capacity, but it also introduces coordination, communication, and operational overhead.

### Parallelism and Distribution

A distributed engine divides data into partitions. Tasks can process different partitions in parallel. Some operations require data to move between partitions, increasing execution cost.

### Pandas vs PySpark

| Dimension | Pandas | PySpark |
|---|---|---|
| Typical execution | Single machine | Distributed engine or local Spark |
| Execution model | Generally eager | Lazy transformations |
| Scaling | Limited by one machine's resources | Can scale across cluster resources |
| Typical fit | Small and medium data analysis | Large-scale distributed processing |

PySpark is not automatically faster for small datasets. Spark startup and execution overhead may make it slower for small workloads.

## 3. Introduction to Apache Spark

Apache Spark is an open-source processing engine for large-scale data processing and analytics. PySpark is its Python API.

The notebook introduces these components:

| Component | Purpose |
|---|---|
| Spark Core | Distributed execution engine |
| Spark SQL | Structured data processing and SQL |
| Structured Streaming | Stream processing |
| MLlib | Machine Learning functionality |
| PySpark | Python interface to Spark |

## 4. Spark Architecture

The notebook explains the roles of:

- **Driver:** runs the application, creates the SparkSession, builds execution plans, and coordinates work.
- **Executors:** run tasks, process partitions, and may cache data.
- **Cluster Manager:** allocates resources in a cluster. Examples include Standalone, YARN, and Kubernetes.

It presents a simplified execution flow:

```text
PySpark Application
        |
      Driver
        |
    Logical Plan
        |
  Query Optimization
        |
    Physical Plan
        |
   Jobs and Stages
        |
 Tasks on Partitions
        |
     Executors
        |
 Results / Written Data
```

The practical environment uses local mode. It demonstrates the Spark programming model, but not the resource distribution or failure behavior of a multi-node cluster.

## 5. Set Up PySpark in Google Colab

The notebook installs PySpark in the active Colab runtime and verifies the Python, platform, and PySpark versions.

It creates a SparkSession using:

```python
spark = (
    SparkSession.builder
    .appName("AdventureWorks_Big_Data_Fundamentals")
    .master("local[*]")
    .config("spark.sql.shuffle.partitions", "4")
    .getOrCreate()
)
```

`local[*]` uses the available logical CPU cores in the current runtime. It does not create a multi-machine cluster. Package installation may need to be repeated after a runtime reset.

## 6. SparkSession and DataFrame Fundamentals

The notebook demonstrates:

- Creating a SparkSession.
- Defining an explicit schema with Spark data types.
- Creating a DataFrame from Python records.
- Inspecting schema, columns, data types, and row counts.
- Creating a Spark DataFrame from a small Pandas DataFrame.

Common inspection operations include:

```python
sales_df.show()
sales_df.printSchema()
sales_df.columns
sales_df.dtypes
sales_df.count()
```

**Driver memory consideration:** `collect()` and conversions such as `toPandas()` bring data to the driver process. They should only be used when the result is known to be small enough for driver memory. For larger datasets, prefer distributed operations and limited samples.

## 7. DataFrame Transformations and Actions

### Transformations

A transformation defines a new DataFrame. The notebook introduces examples such as:

- `select()`
- `filter()` and `where()`
- `withColumn()`
- `withColumnRenamed()`
- `drop()`
- `distinct()`
- `groupBy()`
- `join()`
- `orderBy()`

### Actions

Actions request a result or output and trigger execution. Examples include:

- `show()`
- `count()`
- `collect()`
- `first()`
- `take()`
- `write()`

### Lazy Evaluation

Transformations generally build a logical plan instead of immediately processing all records. An action triggers execution. Spark can optimize the chain before running it.

The practical example filters sales by territory, selects required columns, inspects the plan with `explain()`, and then triggers execution with `show()`.

The notebook also creates derived sales fields, including gross sales, net sales, order year, and order month, then demonstrates renaming and dropping columns.

## 8. Data Cleaning, Aggregations, and Joins

### Missing Values

The notebook introduces `isNull()`, `isNotNull()`, `fillna()`, `dropna()`, and `coalesce()`.

The practical example profiles missing values by column and removes records that have missing values in the selected required fields. The notebook emphasizes that the correct treatment depends on business meaning; missing values should not be replaced automatically.

### Duplicate Records

`dropDuplicates()` removes duplicate rows based on all columns or a selected subset. The example deduplicates sales-line records using `order_id` and `line_number`.

In production, deduplication rules should reflect the business key and source-system semantics.

### Aggregations

The notebook uses `groupBy()` with functions such as:

- `count()`
- `sum()`
- `avg()`
- `min()`
- `max()`
- `countDistinct()`

The sales example calculates total units, gross sales, net sales, distinct orders, and average unit price by product category.

### DataFrame Joins

The notebook introduces inner, left, right, full outer, left semi, and left anti joins. Its practical example enriches sales records with customer names and customer segments using a left join on `customer_id`.

## 9. Spark SQL

Spark SQL allows structured data to be queried using SQL syntax. The DataFrame API and Spark SQL use the same underlying Spark SQL execution engine.

The notebook:

1. Registers DataFrames as temporary views.
2. Creates a `sales` view and a `customers` view.
3. Runs a grouped sales query.
4. Joins sales and customer views to summarize performance by customer segment.

Example:

```sql
SELECT category,
       SUM(quantity) AS total_units,
       ROUND(SUM(net_sales), 2) AS total_net_sales,
       COUNT(DISTINCT order_id) AS distinct_orders
FROM sales
GROUP BY category
ORDER BY total_net_sales DESC
```

## 10. Partitions, Shuffles, and Execution Plans

### Partitions

A partition is a logical division of a dataset that Spark can process as a unit of parallel work. The number and size of partitions influence parallelism and execution efficiency.

The notebook inspects the current number of partitions through the Spark RDD interface.

### Repartition and Coalesce

- `repartition(n)` changes the partition count and performs a shuffle.
- `coalesce(n)` can reduce the partition count with less data movement in common cases.

The practical example repartitions the sales DataFrame into four partitions and then coalesces it into two.

### Execution Plans

`explain()` displays the plan Spark intends to use. Learners are introduced to scans, filters, projections, joins, aggregations, and exchange operators associated with shuffles.

Exact plans depend on the Spark version, input statistics, and configuration.

## 11. Data Sources and Storage Formats

The implemented storage example writes the enriched sales DataFrame to CSV using overwrite mode and a header row, then reads the output back into Spark for inspection.

```python
sales_enriched.write.mode("overwrite") \
    .option("header", True) \
    .csv(csv_output_path)
```

This demonstrates a basic write/read round trip. Spark writes CSV output as a directory containing part files and supporting metadata, rather than necessarily producing one single CSV file.

---

## Practical Work Present in the Notebook

The notebook includes practical code for:

1. Inspecting the Colab runtime's CPU, memory, and platform information.
2. Installing PySpark and checking its version.
3. Creating a SparkSession in local mode.
4. Defining explicit schemas and creating Spark DataFrames.
5. Inspecting DataFrame schemas, columns, types, and row counts.
6. Converting a small Pandas reference dataset into a Spark DataFrame.
7. Applying transformations and triggering actions.
8. Inspecting a query plan with `explain()`.
9. Creating derived sales measures and date attributes.
10. Profiling and handling missing values.
11. Removing duplicate sales-line records.
12. Aggregating sales by category.
13. Joining sales and customer DataFrames.
14. Registering temporary views and querying them with Spark SQL.
15. Inspecting partitions and applying `repartition()` and `coalesce()`.
16. Writing a DataFrame to CSV and reading the output back.

## Coverage Notes — Topics to Add or Expand

The notebook's learning outcomes and Table of Contents mention additional material that is not fully implemented in the supplied version. To keep the learning documentation accurate:

| Topic | Status in supplied notebook |
|---|---|
| Caching and persistence | Mentioned in learning outcomes, but no dedicated practical section is present |
| Parquet storage | Listed in learning outcomes, but the implemented storage example covers CSV only |
| AdventureWorks Applied Workshop | Listed in Table of Contents, but no separate workshop section is present |
| Practical Challenge | Listed in Table of Contents, but no separate challenge section is present |
| Multi-node cluster deployment | Not implemented; the notebook uses `local[*]` mode in Colab |

These are useful candidates for a future notebook revision. The current README describes the practical content that is actually present.

---

## Environment and Requirements

### Recommended environment

- Google Colab.
- Python runtime supported by the installed PySpark version.
- Internet access during runtime setup to install PySpark.

### Main libraries and APIs

- `pyspark`
- `pyspark.sql.SparkSession`
- `pyspark.sql.types`
- `pyspark.sql.functions`
- `pandas` for a small reference-data example

### Setup

1. Open the notebook using the Colab badge at the top of this README.
2. Run the installation cell to install PySpark.
3. Run the version and runtime checks.
4. Create the SparkSession.
5. Execute the notebook cells in order.
6. Inspect intermediate DataFrames, schemas, execution plans, and saved output.

No local Spark cluster installation is required for the supplied Colab workflow.

## Connection to Previous and Next Units

| Unit | Main focus | Contribution |
|---|---|---|
| DE 01 — Database Fundamentals & SQL | Relational querying and source validation | SQL foundations |
| DE 02 — Data Warehousing & Dimensional Modeling | Facts, dimensions, and grain | Analytical model concepts |
| DE 03 — Python Data Ingestion & API Integration | Files and REST API extraction | Source acquisition |
| DE 04 — ETL, ELT & Incremental Data Pipelines | Repeatable batch processing | Pipeline design and validation |
| **DE 05 — Apache Spark & Big Data Fundamentals** | **Spark DataFrames and distributed processing concepts** | **Scale structured-data transformations** |
| DE 06 and later | Workflow orchestration and lakehouse concepts | Operationalize and manage data workflows |

---

## Readiness Checklist

- [ ] Explain the Five Vs of Big Data.
- [ ] Distinguish structured, semi-structured, and unstructured data.
- [ ] Explain when distributed processing may be useful.
- [ ] Compare vertical and horizontal scaling.
- [ ] Describe the roles of the Spark driver, executors, and cluster manager.
- [ ] Explain why Colab `local[*]` is not a multi-node cluster.
- [ ] Create a SparkSession.
- [ ] Define an explicit schema and create a DataFrame.
- [ ] Inspect DataFrame structure and data types.
- [ ] Distinguish transformations from actions.
- [ ] Explain lazy evaluation.
- [ ] Create derived columns using Spark functions.
- [ ] Profile and handle missing values.
- [ ] Remove duplicates using a defined key.
- [ ] Aggregate and join DataFrames.
- [ ] Register temporary views and query them with Spark SQL.
- [ ] Explain partitions and shuffles.
- [ ] Use `repartition()` and `coalesce()`.
- [ ] Inspect a Spark execution plan.
- [ ] Write a DataFrame to CSV and read it back.

## Key Takeaways

- Big Data is about the challenges created by scale, speed, variety, complexity, and data quality—not file size alone.
- Distributed processing can increase processing capacity, but it introduces coordination and data-movement costs.
- Spark provides DataFrame and SQL interfaces for structured data processing.
- Transformations build a plan; actions trigger execution.
- Joins and aggregations can cause shuffles, so understanding execution plans and partitions matters.
- Data cleaning rules should reflect business meaning and data requirements.
- Spark's local mode is useful for learning, but it is not equivalent to production cluster deployment.
- Choosing an appropriate processing engine depends on workload size, complexity, performance needs, and operational constraints.

---

**Unit:** DE 05 — Apache Spark & Big Data Fundamentals  
**Program:** Data Science & AI — Stage 3: Data Engineering & Big Data  
**Notebook:** `DE_05_Apache_Spark_and_Big_Data.ipynb`
