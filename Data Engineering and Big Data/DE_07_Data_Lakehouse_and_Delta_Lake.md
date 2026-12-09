# DE 07 — Data Lakehouse & Delta Lake

[![Open in Google Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/drive/1JEH0Y0khahpI0qI8jD4uSzMpMItKR-Mh?usp=sharing)

**Stage 3: Data Engineering & Big Data | Data Science & AI Program**

---

## Overview

This unit introduces the **Data Lakehouse** architecture and demonstrates how **Delta Lake** adds reliable table-management capabilities to data stored in a data lake.

Using an AdventureWorks-style sales scenario, you will work with Apache Spark and Delta Lake to create and manage Delta tables, handle schema changes, apply updates and deletes, perform upserts with `MERGE`, inspect table history, and build a complete Bronze–Silver–Gold data workflow.

The unit connects the skills developed in the previous Data Engineering modules:

- **DE 01 — Database Fundamentals & SQL:** relational data and SQL foundations.
- **DE 02 — Data Warehousing & Dimensional Modeling:** analytical models, facts, dimensions, and grain.
- **DE 03 — Python Data Ingestion & API Integration:** collecting data from files and APIs.
- **DE 04 — ETL, ELT & Incremental Data Pipelines:** repeatable data-processing logic.
- **DE 05 — Apache Spark & Big Data Fundamentals:** distributed data processing with PySpark.
- **DE 06 — Apache Airflow & Workflow Orchestration:** coordinating and monitoring workflow execution.
- **DE 07 — Data Lakehouse & Delta Lake:** reliable table management and layered analytical data products.

**Business objective:** Build a reliable lakehouse workflow that preserves incoming data, improves data quality through controlled processing layers, and publishes trusted datasets for analytics and reporting.

## Learning Outcomes

By the end of this unit, you should be able to:

- Explain the differences between data lakes, data warehouses, and lakehouse architectures.
- Identify the main components of a modern lakehouse platform.
- Distinguish file formats from table formats, including the roles of Parquet and Delta Lake.
- Explain how the Delta transaction log supports committed table versions and reliable operations.
- Describe ACID transaction properties in the context of lake tables.
- Create, read, and write Delta tables using PySpark.
- Apply schema enforcement and controlled schema evolution.
- Perform update, delete, and upsert operations using `MERGE`.
- Inspect table history and read previous table versions using time travel.
- Explain retention and `VACUUM` considerations.
- Describe the Bronze, Silver, and Gold layers of the Medallion Architecture.
- Apply data-quality checks, quarantine invalid records, and reconcile layer outputs.
- Build and validate an end-to-end Spark and Delta Lake workflow.
- Explain the different responsibilities of Spark, Delta Lake, and Airflow in a data platform.

## Table of Contents

1. [Modern Data Platform Fundamentals](#1-modern-data-platform-fundamentals)
2. [Data Lake vs Data Warehouse vs Lakehouse](#2-data-lake-vs-data-warehouse-vs-lakehouse)
3. [Lakehouse Architecture Components](#3-lakehouse-architecture-components)
4. [File Formats and Table Formats](#4-file-formats-and-table-formats)
5. [Introduction to Delta Lake](#5-introduction-to-delta-lake)
6. [ACID Transactions](#6-acid-transactions)
7. [Set Up PySpark and Delta Lake](#7-set-up-pyspark-and-delta-lake)
8. [Delta Tables: Read and Write](#8-delta-tables-read-and-write)
9. [Schema Enforcement and Schema Evolution](#9-schema-enforcement-and-schema-evolution)
10. [Updates, Deletes, and MERGE](#10-updates-deletes-and-merge)
11. [Table History and Time Travel](#11-table-history-and-time-travel)
12. [Medallion Architecture](#12-medallion-architecture)
13. [AdventureWorks Lakehouse Workshop](#13-adventureworks-lakehouse-workshop)
14. [Practical Challenge](#14-practical-challenge)

---

## 1. Modern Data Platform Fundamentals

Explore how a modern data platform brings together source systems, ingestion, storage, processing, metadata management, governance, orchestration, and data consumption.

The unit clarifies where common platform technologies fit:

| Technology / Layer | Main responsibility |
|---|---|
| SQL and relational databases | Query and manage relational data |
| Apache Spark | Process and transform data |
| Delta Lake | Provide reliable table capabilities over data files |
| Apache Airflow | Coordinate and schedule workflow tasks |
| BI tools | Consume curated data for reporting and analysis |
| Machine Learning tools | Use prepared datasets for model development |

## 2. Data Lake vs Data Warehouse vs Lakehouse

Compare the three common data-platform approaches:

- **Data Lake:** stores large volumes of raw and processed data in different formats.
- **Data Warehouse:** supports structured, governed, and optimized analytical workloads.
- **Data Lakehouse:** combines flexible lake storage with table-management capabilities such as transactions, schema management, and time travel.

The notebook also compares their characteristics and explains why a lakehouse is an architecture assembled from multiple components—not one product or file format.

## 3. Lakehouse Architecture Components

Identify the responsibilities of the main components of a lakehouse:

- Storage
- File formats
- Table formats
- Catalogs
- Compute engines
- Workflow orchestration
- Governance

Examples include Amazon S3, Azure Data Lake Storage, Google Cloud Storage, Parquet, Delta Lake, Apache Iceberg, Apache Hudi, Spark, Flink, Trino, and Apache Airflow.

## 4. File Formats and Table Formats

Understand the difference between the format used to encode data files and the technology used to manage a logical table across multiple files.

**File formats covered:**
- CSV
- JSON
- Parquet
- ORC
- Avro

**Table formats covered:**
- Delta Lake
- Apache Iceberg
- Apache Hudi

A comparison of Parquet and Delta Lake explains that Delta tables commonly use Parquet data files together with a transaction log to track committed table changes and versions.

## 5. Introduction to Delta Lake

Learn how Delta Lake adds transactional table capabilities to data lakes.

The notebook explains the role of the `_delta_log` directory and how it works with the table's Parquet data files. It emphasizes that a Delta table is not one large file: it is a logical table represented by data files and transaction-log metadata.

## 6. ACID Transactions

Explore the four ACID properties in a lakehouse context:

- **Atomicity:** a transaction succeeds or fails as a unit.
- **Consistency:** a transaction preserves defined rules.
- **Isolation:** readers see committed table states rather than partial changes.
- **Durability:** committed changes are recorded as table versions.

## 7. Set Up PySpark and Delta Lake

Prepare the Google Colab environment and configure Spark with Delta Lake support.

The notebook uses the matching package line:

- `pyspark==4.0.0`
- `delta-spark==4.0.0`

It creates a Spark session with the Delta extensions and catalog configuration, imports the required PySpark and Delta Lake modules, and prepares a working directory for the exercises.

## 8. Delta Tables: Read and Write

Work with an AdventureWorks-style sales dataset whose grain is one record per order line.

Practical activities include:

- Defining an explicit PySpark schema.
- Creating a Spark DataFrame from sample sales records.
- Writing the DataFrame as a Delta table.
- Reading the Delta table back into Spark.
- Inspecting the table's directory structure and identifying Parquet data files and Delta transaction metadata.

## 9. Schema Enforcement and Schema Evolution

Explore how Delta Lake manages table structure as source data changes.

- **Schema enforcement:** examine how an incoming DataFrame with an additional field is handled when appended to an existing Delta table.
- **Schema evolution:** use the `mergeSchema` write option to demonstrate a controlled additive schema change and inspect the evolved table.

The notebook highlights that schema evolution should be deliberate rather than an automatic acceptance of every incoming field.

## 10. Updates, Deletes, and MERGE

Apply common data-modification operations to a Delta table:

- **UPDATE:** change a matching sales record.
- **DELETE:** remove a matching record from the current table snapshot.
- **MERGE:** update an existing order line and insert a new order line when no match exists.

The `MERGE` example uses the order ID and order-line number as the matching key. Assertions are used to validate the updated and inserted records.

## 11. Table History and Time Travel

Explore Delta Lake's version history and historical data access.

- Inspect table history, including version, timestamp, operation, and operation parameters.
- Read a previous table version using `versionAsOf`.
- Compare an earlier version with the current table state.
- Understand how retention policies and `VACUUM` affect the availability of historical files and time-travel queries.

**Important:** The notebook discusses safe classroom practice and does not treat aggressive `VACUUM` operations as a routine exercise. Removing historical files can affect the ability to read older versions.

## 12. Medallion Architecture

Understand how data is progressively refined through three logical layers:

| Layer | Purpose | Typical responsibilities |
|---|---|---|
| **Bronze** | Raw / ingested data | Preserve source records and add ingestion metadata |
| **Silver** | Clean / validated data | Apply data types, validation, standardization, and deduplication |
| **Gold** | Business-ready data | Publish aggregates, KPIs, and analytical data products |

The notebook also discusses data quality across the layers, including completeness, validity, uniqueness, consistency, and traceability.

## 13. AdventureWorks Lakehouse Workshop

Build an end-to-end sales lakehouse workflow using an instructional AdventureWorks-style source batch.

The sample intentionally includes a duplicate order-line key and a record with an invalid quantity so that data-quality handling can be demonstrated.

### Bronze Layer

- Preserve incoming source records.
- Add ingestion timestamp, source-system name, and batch ID.
- Write the Bronze dataset as a Delta table.
- Read the persisted table and inspect its records.

### Bronze Data Profiling

- Count source records.
- Identify missing order IDs and customer IDs.
- Detect non-positive quantities.
- Identify duplicate order-line business keys.

### Silver Layer

- Apply required-field and business-rule validation.
- Separate valid and rejected records.
- Remove duplicate order-line keys.
- Calculate `gross_sales` and `net_sales`.
- Derive sales year and month.
- Persist valid records and rejected records in separate Delta tables.

### Gold Layer

Create business-ready sales summaries:

- Sales by year, month, and category.
- Sales by year, month, and territory.
- Units sold, order counts, gross sales, and net sales.

Persist the Gold outputs as Delta tables and read them back for verification.

### Reconciliation and Querying

- Compare Bronze, Silver, and quarantine record counts.
- Reconcile Silver and Gold net-sales totals.
- Inspect Delta table history for the pipeline layers.
- Register Gold outputs as temporary views.
- Query Gold data using Spark SQL.

## 14. Practical Challenge — Build a Customer Performance Lakehouse

Apply the same lakehouse concepts to a customer performance scenario.

Build a Bronze–Silver–Gold workflow using the supplied customer order-line records.

**Bronze**
- Preserve incoming customer-order records.
- Add ingestion metadata.
- Write the raw layer as a Delta table.

**Silver**
- Validate required customer and order fields.
- Reject invalid quantities and negative sales values.
- Remove duplicate order-line keys.
- Calculate gross and net sales.
- Persist valid and rejected records separately.

**Gold**
- Aggregate performance by customer.
- Calculate distinct orders, units sold, gross sales, and net sales.
- Sort customers by net sales.
- Write the Gold result as a Delta table.

**Validation**
- Compare Silver and Gold net-sales totals.
- Verify the customer aggregation grain.
- Inspect Delta table history.
- Read the Gold table back and confirm its row count.

---

## Environment and Tools

| Tool | Purpose |
|---|---|
| Google Colab | Notebook execution environment |
| Python | General-purpose programming language |
| Apache Spark / PySpark | Data processing and transformations |
| Delta Lake | Transactional table management |
| Parquet | Columnar data-file format |
| Spark SQL | SQL querying over Spark DataFrames and temporary views |

### Runtime and Storage Boundaries

This notebook runs Spark in **local mode** inside the Google Colab virtual machine. Its lakehouse directories are created in the Colab runtime and are temporary.

The exercises demonstrate Delta Lake functionality, but they do **not** deploy a production cloud lakehouse or a multi-node Spark cluster.

A production implementation normally requires durable object storage, a catalog, identity and access controls, governance, monitoring, backup, and an appropriate retention strategy.

The sample business records are instructional AdventureWorks-style data. They are not presented as a direct export from an AdventureWorksDW2022 SQL Server database.

## Important Technical Notes

- Spark processes data; Delta Lake manages reliable table capabilities over data files; Airflow coordinates workflow execution. These responsibilities are related but not interchangeable.
- A Delta table commonly stores data in Parquet files and uses `_delta_log` to track committed table state.
- `mergeSchema` demonstrates additive schema evolution; it should be used with an intentional schema-change policy.
- `DELETE` changes the current table state, while historical files may remain available until retention and cleanup policies make them eligible for removal.
- Time travel depends on the historical data files still being retained.
- The workshop uses `dropDuplicates` on the order-line key. In production, if duplicate records can contain different values, define a deterministic rule for selecting the winning record (for example, based on source priority or update timestamp).
- The notebook explains Airflow's role in the platform but does not implement or execute an Airflow DAG.

## Recommended Study Approach

1. Review the architecture concepts before running the code.
2. Pay special attention to the difference between file formats and table formats.
3. Run the Delta write/read example and inspect the table directory.
4. Observe how schema enforcement and schema evolution affect writes.
5. Run UPDATE, DELETE, and MERGE, then inspect the table history.
6. Compare the current table with an earlier version using time travel.
7. Trace the Bronze–Silver–Gold workflow from source records to analytical outputs.
8. Complete the customer performance challenge independently and verify every reconciliation assertion.

## Completion Checklist

- [ ] I can explain the difference between a data lake, a data warehouse, and a lakehouse.
- [ ] I can distinguish file formats from table formats.
- [ ] I can explain how Parquet and the Delta transaction log work together.
- [ ] I can create, read, and write a Delta table using PySpark.
- [ ] I understand schema enforcement and controlled schema evolution.
- [ ] I can perform UPDATE, DELETE, and MERGE operations.
- [ ] I can inspect Delta table history and query an earlier version.
- [ ] I understand retention and the risks associated with VACUUM.
- [ ] I can explain the Bronze, Silver, and Gold layers.
- [ ] I can validate records, quarantine rejected data, and reconcile outputs.
- [ ] I can build and validate the customer performance lakehouse challenge.
- [ ] I understand the different responsibilities of Spark, Delta Lake, and Airflow.

## Key Takeaways

- A lakehouse combines flexible lake storage with reliable table-management capabilities.
- A lakehouse is an architecture, not a single product or file format.
- Parquet is a file format; Delta Lake is a table format and storage framework.
- Delta Lake uses a transaction log to manage committed table versions.
- ACID transactions support reliable table operations.
- Schema enforcement protects table structure, while schema evolution supports controlled changes.
- Delta Lake supports update, delete, merge, history, and time-travel operations.
- Time travel depends on historical files being retained.
- Bronze preserves ingested data, Silver creates trusted data, and Gold provides business-ready outputs.
- Data quality, quarantine, reconciliation, and lineage are important across Medallion layers.
- Spark, Delta Lake, and Airflow have different responsibilities in a modern data platform.
- A production lakehouse also needs durable storage, catalogs, governance, security, monitoring, and operational maintenance.

## Technical References

- [Delta Lake Documentation](https://docs.delta.io/)
- [Delta Lake Quick Start](https://docs.delta.io/quick-start/)
- [Delta Lake — Getting Started](https://delta.io/learn/getting-started/)
- [Apache Iceberg Documentation](https://iceberg.apache.org/docs/latest/)
- [Apache Iceberg Specification](https://iceberg.apache.org/spec/)
- [Apache Hudi Documentation](https://hudi.apache.org/docs/overview/)
- [Apache Spark — PySpark Documentation](https://spark.apache.org/docs/latest/api/python/)
