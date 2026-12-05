# DE 03 — Python Data Ingestion & API Integration

[![Open in Google Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/drive/1GdAtkVBVajD3VLaLL2PgbI4kQeC_eOMy?usp=sharing)

**Stage 3: Data Engineering & Big Data | Data Science & AI Program**

---

## Overview

This unit introduces practical data ingestion using Python. Learners collect data from local CSV and JSON files, retrieve records from a public REST API, inspect JSON responses, integrate related datasets, and save extracted data for later processing.

The notebook uses an **AdventureWorks business scenario** to demonstrate how information may be distributed across sales exports, product catalogues, customer platforms, and delivery services.

The main focus is **extraction and source integration**. Detailed transformation logic, incremental loading, pipeline orchestration, and distributed processing are reserved for later Data Engineering units.

## Business Scenario — AdventureWorks

AdventureWorks needs a consolidated view of customer orders and delivery performance. Relevant information comes from different systems:

| Source | Example information | Access method in this unit |
|---|---|---|
| Sales export | Orders and order details | Local CSV sample |
| Product catalogue | Product attributes and categories | Local JSON sample |
| Delivery service | Shipment status and delivery updates | Nested JSON example |
| Customer platform | Customer profile information | Public demonstration REST API and controlled reference data |

The sales and product records are instructional sample data created by the notebook. The API exercises use **JSONPlaceholder**, a public demonstration API. These API records are not actual AdventureWorks customer records and should not be treated as production business data.

## Learning Outcomes

By the end of this unit, you should be able to:

- Explain the role of data ingestion in a data engineering workflow.
- Distinguish batch ingestion from streaming ingestion at a conceptual level.
- Read CSV and JSON files using Python and Pandas.
- Inspect file structure, columns, data types, record counts, and missing values.
- Configure file-reading options such as selected columns, explicit data types, date parsing, delimiters, and missing-value markers.
- Explain REST API concepts, including endpoints, HTTP methods, query parameters, headers, status codes, and JSON responses.
- Send HTTP GET requests using the Requests library.
- Handle timeouts, unsuccessful responses, connection errors, and JSON decoding failures.
- Convert flat and nested JSON payloads into tabular structures.
- Identify business keys and integrate related datasets.
- Validate expected relationships when merging DataFrames.
- Preserve source identifiers and distinguish source data from ingested or prepared data.
- Save extracted datasets as reusable CSV and JSON files and verify the saved outputs.

---

## Notebook Roadmap

| Section | Topic | Main Focus |
|---|---|---|
| 1 | Data Ingestion Fundamentals | Ingestion definition, batch vs. streaming, ingestion workflow |
| 2 | Preparing the Working Environment | Python libraries, project folders, reproducible sample files |
| 3 | File-Based Ingestion: CSV | Reading CSV, inspecting data, configuring data types and parsing options |
| 4 | File-Based Ingestion: JSON | Reading JSON, nested objects, arrays, normalization |
| 5 | REST API Fundamentals | APIs, REST, endpoints, HTTP methods, requests and responses, status codes |
| 6 | Making API Requests with Python | Requests library, GET requests, query parameters, timeouts, error handling |
| 7 | Working with JSON API Responses | Inspecting payloads, DataFrames, normalization, selecting business fields |
| 8 | Integrating Multiple Data Sources | Business keys, schema inspection, DataFrame merges, relationship validation |
| 9 | Saving Ingested Data | CSV and JSON exports, reloading and verifying saved files |

## 1. Data Ingestion Fundamentals

Understand ingestion as the process of collecting data from one or more sources and transferring it to a destination where it can be stored, processed, or analyzed.

The notebook introduces two common ingestion patterns:

- **Batch ingestion:** collects records in groups, often on a schedule or when files become available.
- **Streaming ingestion:** captures events continuously or as they are produced.

A basic ingestion workflow is:

```text
Identify the Source
        |
        v
Connect to the Source
        |
        v
Retrieve the Records
        |
        v
Inspect the Response
        |
        v
Store the Received Data
        |
        v
Make It Available for Processing
```

A reliable ingestion process should preserve enough information to identify the source and when the data was collected.

## 2. Preparing the Working Environment

The notebook is designed for **Google Colab** and can also be used in VS Code when a Python environment is available.

### Main libraries

- `pandas` — tabular data ingestion and manipulation.
- `requests` — HTTP requests to REST APIs.
- `json` — reading and writing JSON data.
- `pathlib` — creating and managing file paths.
- `datetime` — date and time support.

### Workspace structure

The notebook creates a project workspace similar to:

```text
adventureworks_ingestion/
|
|-- data/
|   |-- source/
|   |-- raw/
|   |-- reference/
|
|-- outputs/
|
|-- notebooks/
```

It also creates reproducible local sample files representing sales exports and product catalogue data.

## 3. File-Based Ingestion: CSV

Learners use `pd.read_csv()` to load tabular records into a Pandas DataFrame and inspect the resulting structure.

### Inspection operations

- `head()` and `tail()` — inspect sample records.
- `shape` — check the number of rows and columns.
- `columns` — inspect field names.
- `dtypes` — inspect inferred data types.
- `info()` — review the DataFrame structure.
- `describe()` — inspect descriptive statistics.

### Important `read_csv()` options

| Parameter | Purpose |
|---|---|
| `usecols` | Read selected columns |
| `dtype` | Specify column data types |
| `parse_dates` | Parse selected columns as dates |
| `na_values` | Define additional missing-value markers |
| `sep` | Specify the delimiter |
| `nrows` | Read a limited number of rows |
| `encoding` | Specify text encoding |

The notebook also demonstrates semicolon-delimited files and custom missing-value markers.

**Key principle:** automatic type inference is useful, but identifiers should not automatically be treated as quantities. Choose data types according to the meaning of each field.

## 4. File-Based Ingestion: JSON

JSON is a text-based data interchange format commonly used by APIs and applications.

The notebook covers:

- Reading JSON files with `pd.read_json()`.
- Understanding JSON objects and arrays.
- Inspecting nested objects.
- Converting nested records into tabular structures.
- Using `pd.json_normalize()` to flatten nested data.
- Using `record_path` to convert arrays of child records into rows.
- Using `meta` to retain selected parent-level attributes.

These techniques are useful when API responses contain nested customer, address, company, shipment, or order information.

## 5. REST API Fundamentals

The notebook introduces the concepts needed to communicate with external services.

### Core concepts

- **API:** an interface that allows software systems to communicate.
- **REST API:** an API style that commonly exposes resources through URLs and HTTP methods.
- **Endpoint:** a specific URL used to access a resource or operation.
- **Request:** the message sent by the client.
- **Response:** the message returned by the server.

### HTTP methods

| Method | Common purpose |
|---|---|
| `GET` | Retrieve a resource |
| `POST` | Create a resource |
| `PUT` | Replace a resource |
| `PATCH` | Partially update a resource |
| `DELETE` | Remove a resource |

The practical exercises focus on `GET` because the main goal is data extraction.

### HTTP response status codes

| Code | Meaning |
|---|---|
| 200 | OK |
| 201 | Created |
| 204 | No Content |
| 400 | Bad Request |
| 401 | Unauthorized |
| 403 | Forbidden |
| 404 | Not Found |
| 429 | Too Many Requests |
| 500 | Internal Server Error |
| 503 | Service Unavailable |

A successful JSON decode does not prove that the HTTP request succeeded. Check the response status before using the returned data.

## 6. Making API Requests with Python

The notebook uses the `requests` library to send HTTP GET requests to JSONPlaceholder.

Example endpoint:

```text
https://jsonplaceholder.typicode.com/users
```

The exercises cover:

- Sending a GET request.
- Inspecting the response object, status code, URL, and headers.
- Calling `raise_for_status()` before processing the response.
- Decoding JSON with `.json()`.
- Passing filters through the `params` argument.
- Setting a request timeout.
- Handling timeout, HTTP, connection, request, and JSON decoding errors.

A reusable `get_json()` helper is introduced to organize request logic and return decoded JSON when the request succeeds.

**Important:** the demonstration API is public and does not represent a production integration. Real business APIs may require authentication, API keys, access tokens, rate-limit handling, and provider-specific rules.

## 7. Working with JSON API Responses

API responses can contain a list of records, a single object, nested structures, or metadata.

The notebook demonstrates:

- Inspecting the response type and structure.
- Converting a list of JSON objects into a DataFrame with `pd.DataFrame()`.
- Flattening nested fields using `pd.json_normalize()`.
- Selecting fields required by a business use case.
- Renaming API fields to clearer business names.

The customer example selects fields such as user ID, name, username, email, city, and company name.

## 8. Integrating Multiple Data Sources

Business questions often require data from more than one source. The notebook uses sample orders, product catalogue records, and customer information to demonstrate integration.

### Identify business keys

A business key identifies an entity or connects related records. Examples include:

- `customer_id` — connects customer records to orders.
- `product_id` — connects products to order lines.
- `order_id` — connects order headers to their line items.

Before joining datasets, confirm that:

- The key exists in both datasets.
- The data types are compatible.
- Both fields represent the same business entity.
- The expected relationship is understood.

### Important identifier lesson

The public API's user IDs do not match the customer IDs in the sample AdventureWorks-style orders. The notebook explicitly warns that matching column names do not prove that identifiers refer to the same entities.

A controlled customer reference dataset with matching sample IDs is created for the merge exercise.

### Pandas merge validation

The notebook uses `DataFrame.merge()` and introduces join types:

| Join type | Meaning |
|---|---|
| Inner | Keep matching records only |
| Left | Keep all records from the left dataset |
| Right | Keep all records from the right dataset |
| Outer | Keep records from both datasets |

It also uses the `validate` parameter. For example, `many_to_one` checks that multiple order records can match a single customer reference record without unexpected duplicate customer keys.

Product information is also joined to sample order-line records using `product_id`.

## 9. Saving Ingested Data

The notebook distinguishes between:

- **Source data:** the original file or API response as received.
- **Ingested data:** the records loaded into the working environment.
- **Prepared data:** records that have been selected, standardized, or transformed.

Learners save DataFrames in reusable formats:

- `DataFrame.to_csv()` for CSV output.
- `DataFrame.to_json()` for JSON output.
- `index=False` to avoid adding the DataFrame index as an extra CSV column.
- `orient="records"` to save JSON as a list of row objects.

The final exercise reloads the saved files and verifies that the record counts match the original DataFrames.

---

## Practical Learning Activities

The notebook's demonstrations and exercises provide practice in:

1. Creating a reproducible project workspace.
2. Generating local sales CSV and product JSON source files.
3. Reading and inspecting CSV data.
4. Configuring CSV parsing options and missing-value markers.
5. Reading and normalizing flat and nested JSON.
6. Inspecting a nested shipment record.
7. Sending requests to JSONPlaceholder.
8. Filtering API records with query parameters.
9. Handling request errors and timeouts.
10. Converting API responses into DataFrames.
11. Selecting and renaming customer fields.
12. Checking identifiers before integrating datasets.
13. Merging orders with a controlled customer reference table.
14. Enriching order lines with product catalogue attributes.
15. Saving extracted data and verifying the saved outputs.

## Expected Outputs

The notebook creates a local workspace and sample data, then writes extracted datasets under the `data/raw/` directory.

The named outputs include:

| Output | Format | Purpose |
|---|---|---|
| `orders_ingested.csv` | CSV | Persist the ingested orders DataFrame |
| `customers_from_api.json` | JSON | Persist selected customer fields from the demonstration API |

The notebook also creates source CSV and JSON files and intermediate DataFrames for customer and product integration.

---

## Environment and Requirements

### Recommended environment

- Google Colab, or
- VS Code with a Python environment.

### Python libraries

```python
import json
from pathlib import Path
from datetime import datetime, timezone

import pandas as pd
import requests
```

Google Colab is designed to provide a ready-to-use environment for the exercises. If running locally, install the required libraries and ensure the environment has internet access for the API requests.

## Connection to Previous and Next Units

| Unit | Main focus | How it connects |
|---|---|---|
| DE 01 | Database Fundamentals & SQL | Retrieve and validate relational data |
| DE 02 | Data Warehousing & Dimensional Modeling | Understand facts, dimensions, and grain |
| **DE 03** | **Python Data Ingestion & API Integration** | **Collect data from files and external APIs** |
| DE 04 | ETL/ELT and Incremental Data Pipelines | Build controlled transformations and repeatable data loading |
| Later units | Distributed processing and orchestration | Scale and schedule data workflows |

The extracted datasets from this unit become inputs for later ETL/ELT and pipeline activities.

## Scope Notes

- This notebook demonstrates **file ingestion and basic REST API extraction**.
- The API used is JSONPlaceholder, a public demonstration service.
- The CSV and JSON business records are sample data generated in the notebook.
- The notebook's stated learning outcomes mention pagination, but the visible practical sections do not include a dedicated pagination implementation. Treat pagination as a topic to add or cover separately rather than assuming it is fully practiced here.
- The notebook's Table of Contents lists an applied workshop and practical challenge, but the actual notebook content ends with saving and verifying the extracted files. This README describes the implemented sections and does not claim that a separate workshop or challenge is included.

## Readiness Checklist

- [ ] Explain the purpose of data ingestion.
- [ ] Distinguish batch ingestion from streaming ingestion.
- [ ] Create and organize a project workspace.
- [ ] Read CSV files and inspect their structure.
- [ ] Configure data types, selected columns, delimiters, and missing-value markers.
- [ ] Read JSON files and understand nested structures.
- [ ] Normalize nested JSON into tabular data.
- [ ] Explain REST API endpoints, HTTP methods, and status codes.
- [ ] Send GET requests with query parameters.
- [ ] Check HTTP responses before decoding JSON.
- [ ] Handle timeouts and common request errors.
- [ ] Convert API responses into Pandas DataFrames.
- [ ] Identify and validate business keys before merging datasets.
- [ ] Save extracted datasets as CSV and JSON.
- [ ] Reload and verify saved outputs.

## Key Takeaways

- Data ingestion is the first step in making source data available for downstream processing.
- CSV and JSON require different inspection and parsing approaches.
- REST APIs provide a structured way to retrieve data from external applications.
- Request status, timeouts, and error handling are essential for reliable extraction.
- Nested JSON often needs normalization before it can be analyzed as a table.
- A matching column name does not guarantee that identifiers refer to the same business entity.
- Merge validation helps detect unexpected relationships and duplicate lookup keys.
- Preserve source data and verify saved extracts so that later processing remains traceable.

---

**Unit:** DE 03 — Python Data Ingestion & API Integration  
**Program:** Data Science & AI — Stage 3: Data Engineering & Big Data  
**Notebook:** `DE_03_Python_Data_Ingestion_and_API_Integration.ipynb`
