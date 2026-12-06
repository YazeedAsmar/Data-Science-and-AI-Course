# DE 04 — ETL, ELT & Incremental Data Pipelines

[![Open in Google Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/drive/13eIWQSkxtDjNDTyXh160Ixn9lIB5xP3h?usp=sharing)

**Stage 3: Data Engineering & Big Data | Data Science & AI Program**

---

## Overview

This unit moves from collecting data to building **repeatable data pipelines**. Using Python and Pandas, learners develop a modular batch workflow that extracts source records, transforms and validates them, loads a target dataset, and tracks processing progress with a timestamp-based watermark.

The practical examples use controlled AdventureWorks-style instructional records stored in local files created by the notebook. They simulate the processing logic used in production data pipelines without requiring a connection to a live AdventureWorks database.

The unit introduces ETL and ELT architectures, modular pipeline design, full loading, incremental extraction, finite processing windows, and watermark state management.

> **Scope boundary:** The implemented notebook content currently develops the pipeline foundations through watermark persistence. Topics such as deduplication, idempotent loading, late-arriving records, rejected-record handling, run logging, monitoring, retries, the applied workshop, and the practical challenge appear in the learning outcomes or table of contents but do not have corresponding completed sections in the supplied notebook. They are identified below as planned or pending coverage rather than described as implemented exercises.

## Business Scenario — AdventureWorks

AdventureWorks receives sales and order data from its operational systems. The analytics team needs a trusted dataset for dashboards and downstream Machine Learning work.

The source may provide:

- New orders.
- Changes to existing orders.
- Repeated records caused by exports or retries.
- Records that arrive later than expected.

Simply appending every received file to a target can create duplicates, miss updates, or publish incomplete results. The pipeline therefore needs a defined extraction window, controlled transformations, validation, loading, and processing-state management.

The notebook uses:

- `order_id` as the business key.
- `updated_at` as the source change-tracking field.

**Data provenance:** The records are controlled instructional records that simulate an AdventureWorks source extract. They are not presented as a direct export from AdventureWorksDW2022.

## Learning Outcomes

The unit is designed to develop the ability to:

- Explain ETL and ELT within a data engineering architecture.
- Distinguish ingestion from a complete, repeatable pipeline.
- Separate extraction, transformation, validation, and loading into modular components.
- Define explicit inputs and outputs for pipeline stages.
- Implement full loads and compare replace and append behavior.
- Implement incremental extraction with a finite time window and watermark.
- Explain why a watermark advances only after a successful load.
- Understand duplicate detection, idempotent loading, and late-arriving data.
- Understand validation, rejected records, execution metadata, logging, and failure handling.
- Reconcile source, intermediate, and target datasets.
- Develop an end-to-end incremental pipeline.

The first part of these outcomes is implemented in the current notebook. The later operational topics are listed as intended coverage but require additional notebook sections.

---

## Notebook Roadmap — Implemented Content

| Section | Topic | Main concepts |
|---|---|---|
| 1 | From Data Ingestion to Data Pipelines | Pipeline definition, pipeline stages, notebook vs pipeline |
| 2 | ETL and ELT Architectures | ETL, ELT, architecture differences, design considerations |
| 3 | Designing Modular Pipeline Components | Function contracts, source dataset, extract, transform, validate, load, pipeline runner |
| 4 | Building a Full-Load Pipeline | Full load, replace vs append, limitations |
| 5 | Incremental Data Loading | Change detection, full vs incremental load, finite extraction windows |
| 6 | Watermarks and Change Detection | Watermark state, business vs update vs extraction timestamps, bounded extraction, state persistence |

### 1. From Data Ingestion to Data Pipelines

A data pipeline connects the stages required to move data from a source to a destination and make it usable for business purposes.

The notebook introduces a typical workflow:

```text
Operational Source
       |
       v
    Extract
       |
       v
  Raw / Staging
       |
       v
  Transform
       |
       v
   Validate
       |
       v
     Load
       |
       v
  Curated Dataset
       |
       v
 BI / Analytics / ML
```

It also explains why a production pipeline needs more than a sequence of commands: run identifiers, logging, data quality checks, error handling, recovery, and secure access.

### 2. ETL and ELT Architectures

**ETL — Extract, Transform, Load**

Data is transformed before it is loaded into the final target.

```text
Source → Extract → Transform → Load → Target
```

**ELT — Extract, Load, Transform**

Data is first loaded into the target platform, then transformed within that platform.

```text
Source → Extract → Load Raw Data → Transform in Target → Curated Data
```

The notebook compares the transformation location, initial target contents, processing approach, flexibility, and common use cases. It emphasizes that neither approach is universally better; the choice depends on platform capabilities, data volume, governance, security, latency, and business requirements.

### 3. Designing Modular Pipeline Components

The pipeline is divided into functions with clear responsibilities:

| Component | Responsibility | Example function |
|---|---|---|
| Extract | Retrieve source records without applying business transformations | `extract_orders()` |
| Transform | Standardize and prepare the records | `transform_orders()` |
| Validate | Separate valid and rejected records | `validate_orders()` |
| Load | Write validated records to the target | `load_orders()` |
| Orchestrate | Coordinate the pipeline stages | `run_pipeline()` |

The notebook demonstrates a reproducible source dataset, explicit component inputs and outputs, and a runner that coordinates the functions.

The transformation example standardizes column names, trims text values, converts numeric fields, and creates a derived business measure.

The validation example checks that:

- `order_id` is present.
- `customer_id` is present.
- `order_date` is valid.
- `updated_at` is valid.
- `order_total` is greater than zero.
- `status` belongs to the accepted set.

### 4. Building a Full-Load Pipeline

A **full load** retrieves the complete dataset for a defined entity or scope.

The notebook compares two target behaviors:

- **Replace:** overwrite the target with the newly extracted full dataset.
- **Append:** add the extracted records to the existing target.

It explains why repeatedly appending full snapshots can create duplicates and why full loads may become expensive as source data grows.

### 5. Incremental Data Loading

An **incremental load** processes only records that are new or have changed since a previous successful extraction.

The notebook introduces common change-detection approaches:

- `updated_at` timestamps.
- Increasing sequence identifiers.
- Database Change Data Capture (CDC).
- Source-system change logs.
- API continuation tokens or cursors.

The practical example simulates a new order, an updated order, and an unchanged order. The `updated_at` field is used to identify changes.

### 6. Watermarks and Change Detection

A **watermark** stores the progress point used by an incremental process. For timestamp-based extraction, it commonly represents the latest successfully processed source timestamp.

The notebook distinguishes:

- `order_date` — when the business event occurred.
- `updated_at` — when the source record was last changed.
- `extracted_at` — when the pipeline collected the record.

It introduces a bounded extraction window:

```text
previous_watermark < updated_at <= run_cutoff
```

The upper cutoff defines a finite input set for a run. The notebook also demonstrates a watermark-based extraction function and explains why the watermark must only be committed after the target load and required validations succeed.

```text
Read Previous Watermark
          |
          v
Extract Bounded Changes
          |
          v
Transform and Validate
          |
          v
Load Target Successfully
          |
          v
Commit New Watermark
```

If loading fails, the previous watermark should remain available so the same extraction window can be processed again.

For the exercise, a JSON file represents persistent pipeline state. A production implementation may use a control table, metadata database, or another durable state store.

---

## Practical Work in the Current Notebook

The implemented examples cover:

1. Understanding the difference between a notebook and a repeatable pipeline.
2. Comparing ETL and ELT architectures.
3. Creating a reproducible source dataset.
4. Building separate extract, transform, validate, and load functions.
5. Coordinating the components through a pipeline runner.
6. Implementing full-load behavior.
7. Comparing replace and append strategies.
8. Simulating new and updated source records.
9. Filtering changes using a previous watermark.
10. Defining a finite extraction window with a run cutoff.
11. Calculating a candidate next watermark.
12. Persisting pipeline state in a JSON file.

## Planned Topics Listed in the Notebook Table of Contents

The supplied notebook's Table of Contents also lists the following topics, but the provided file ends during the watermark-persistence section. These topics should be added in a later notebook revision before they are treated as completed practical coverage.

| Planned section | Intended focus |
|---|---|
| 7. Deduplication and Idempotent Loading | Business-key deduplication, latest-change selection, safe retries |
| 8. Late-Arriving Data and Lookback Windows | Reprocessing a recent time range to capture delayed changes |
| 9. Data Validation and Rejected Records | Record-level checks, rejection reasons, valid/rejected outputs |
| 10. Logging, Run Metadata, and Failure Handling | Run IDs, execution metrics, errors, retries, operational evidence |
| 11. Applied Workshop — AdventureWorks Incremental Pipeline | End-to-end implementation combining the pipeline stages |
| 12. Practical Challenge | Independent application and validation of the pipeline concepts |

---

## Environment and Requirements

### Recommended environment

- Google Colab, or
- Jupyter Notebook / VS Code with Python.

### Main libraries

- `pandas` — tabular extraction, transformation, validation, and loading.
- `pathlib` — file and directory management.
- `json` — persistence of pipeline state.
- `datetime` — timestamp and watermark handling.

### Setup

1. Open the notebook using the Google Colab badge above.
2. Run the setup cells to create the local project workspace and instructional source dataset.
3. Execute the pipeline functions in notebook order.
4. Inspect intermediate DataFrames and output files.
5. Review the watermark values before and after each simulated run.

The notebook uses local files and controlled sample records. It does not require a live AdventureWorks database connection.

## Connection to Previous and Next Units

| Unit | Main focus | Contribution |
|---|---|---|
| DE 01 — Database Fundamentals & SQL | Relational data retrieval and validation | Source-query foundations |
| DE 02 — Data Warehousing & Dimensional Modeling | Facts, dimensions, grain, and analytical design | Target-model requirements |
| DE 03 — Python Data Ingestion & API Integration | Files, JSON, and REST API extraction | Source acquisition techniques |
| **DE 04 — ETL, ELT & Incremental Data Pipelines** | **Repeatable processing and loading** | **Reliable batch pipeline implementation** |
| DE 05 and later | Big data processing and workflow orchestration | Scale and schedule data workflows |

This unit focuses on batch pipeline logic. Distributed processing with Apache Spark and workflow scheduling with Apache Airflow are covered in later units.

---

## Readiness Checklist

- [ ] Explain what a data pipeline is and how it differs from a notebook.
- [ ] Describe the stages of a basic data pipeline.
- [ ] Distinguish ETL from ELT.
- [ ] Explain when ETL or ELT may be appropriate.
- [ ] Separate extraction, transformation, validation, and loading into functions.
- [ ] Define clear inputs and outputs for pipeline components.
- [ ] Implement a basic full-load workflow.
- [ ] Explain replace and append load behavior.
- [ ] Compare full and incremental loading.
- [ ] Explain the purpose of a change-tracking field.
- [ ] Define a previous watermark and a finite run cutoff.
- [ ] Extract records inside a bounded incremental window.
- [ ] Distinguish business, update, and extraction timestamps.
- [ ] Explain why a watermark must only advance after successful loading.
- [ ] Persist pipeline state between runs.

## Key Takeaways

- Data ingestion retrieves data; a pipeline adds repeatable processing, validation, loading, and operational control.
- ETL transforms data before final loading, while ELT transforms data after raw data has been loaded into the target platform.
- Modular functions make pipelines easier to test, maintain, and troubleshoot.
- Full loads are simple but can repeatedly process unchanged records.
- Incremental loads reduce repeated work but require reliable change detection and state management.
- A finite extraction window makes each incremental run explicit and repeatable.
- A watermark is pipeline state, not the latest business event date.
- The watermark should only advance after the target load and required checks succeed.

---

**Unit:** DE 04 — ETL, ELT & Incremental Data Pipelines  
**Program:** Data Science & AI — Stage 3: Data Engineering & Big Data  
**Notebook:** `DE_04_ETL_ELT_and_Incremental_Data_Pipelines.ipynb`
