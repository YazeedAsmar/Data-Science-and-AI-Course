# Data Engineering & Big Data
## DE 01 — Database Fundamentals & SQL for Data Engineering

[![Open in Google Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/drive/1oLTgER5AZEJPiACyaHdX36x0xQH6teJn?usp=sharing)

**Stage 3: Data Engineering & Big Data | Data Science & AI Program**

---

## Overview

This unit introduces the database and SQL skills that form the foundation of practical data engineering. Using the **AdventureWorksDW2022** sample data warehouse in Microsoft SQL Server, learners explore a relational database, inspect its structure, write analytical T-SQL queries, validate data quality, and prepare structured extracts for downstream processing.

The focus is on working with an existing dimensional model. Learners query fact and dimension tables as they are stored; dimensional model design is developed further in **DE 02 — Data Warehousing & Dimensional Modeling**.

> **Execution note:** SQL examples are written in T-SQL. Copy them into a SQL query editor connected to your local SQL Server instance through the VS Code **SQL Server (mssql)** extension. They are not Python code cells and must be executed by SQL Server.

## Business Scenario

Adventure Works needs reliable access to sales data for operational reporting, business analysis, and future data engineering workflows. As a junior data engineer, you are responsible for understanding the source database, extracting relevant sales information, combining it with descriptive dimensions, checking the quality of the results, and delivering clean CSV extracts that can be consumed by Python, Spark, or later pipeline stages.

## Learning Outcomes

By the end of this unit, you will be able to:

- Explain the purpose of a DBMS and the structure of a relational database.
- Distinguish databases, schemas, tables, views, rows, columns, and constraints.
- Identify primary keys, foreign keys, and relationships between tables.
- Connect to a local SQL Server instance using the MSSQL extension in VS Code.
- Inspect database metadata, including tables, columns, data types, row counts, and relationships.
- Retrieve, filter, sort, and transform data using core T-SQL statements and functions.
- Handle `NULL` values and understand SQL's three-valued logic.
- Summarize data using aggregate functions, `GROUP BY`, and `HAVING`.
- Join fact and dimension tables while considering join cardinality and row multiplication.
- Build reusable queries with subqueries, CTEs, and set operators.
- Use window functions for ranking, comparisons, and running totals.
- Implement business rules with `CASE` and conditional aggregation.
- Validate completeness, uniqueness, referential integrity, and reconciliation.
- Prepare documented SQL extracts for downstream data engineering workflows.

## Notebook Roadmap

| Section | Topic | Main Focus |
|---|---|---|
| 1 | Database Fundamentals | DBMS, relational model, keys, relationships, data types, database objects |
| 2 | SQL Server Environment and Database Exploration | Connect with VS Code, inspect metadata, tables, columns, and foreign keys |
| 3 | Retrieving Data with `SELECT` | Select columns, `TOP`, `DISTINCT`, aliases, calculated columns |
| 4 | Filtering, Sorting, and `NULL` Handling | `WHERE`, operators, `IN`, `BETWEEN`, `LIKE`, `ORDER BY`, missing values |
| 5 | SQL Expressions and Functions | Numeric, string, date, conversion, and `NULL`-handling functions |
| 6 | Aggregations and Grouped Analysis | Aggregate functions, `GROUP BY`, `HAVING`, distinct counts |
| 7 | Joining Fact and Dimension Tables | Join types, dimension hierarchies, role-playing dates, join cardinality |
| 8 | Subqueries, CTEs, and Set Operators | Nested queries, CTEs, `UNION`, and `UNION ALL` |
| 9 | Window Functions | `OVER`, `PARTITION BY`, ranking, `LAG`, `LEAD`, running totals |
| 10 | Business Logic with `CASE` | Conditional categories and conditional aggregation |
| 11 | Data Quality and SQL Validation | Row counts, `NULL` profiling, duplicate candidates, referential integrity, reconciliation |
| 12 | Data Extraction for Data Engineering | Extraction contracts, sales/customer/product/territory extracts, CSV export |
| 13 | Integrated Practical Challenge | Adventure Works Sales Intelligence |
| 14 | Unit Review | Readiness checklist and key takeaways |

## Database and Technical Environment

### Required database

**AdventureWorksDW2022** — a sample dimensional database used throughout the practical activities.

The notebook works with the existing sales fact and dimension tables, including:

- `dbo.FactInternetSales`
- `dbo.DimCustomer`
- `dbo.DimProduct`
- `dbo.DimProductSubcategory`
- `dbo.DimProductCategory`
- `dbo.DimDate`
- `dbo.DimSalesTerritory`

### Required tools

- Microsoft SQL Server 2025 (local instance).
- Visual Studio Code.
- Microsoft **SQL Server (mssql)** extension for VS Code.
- A restored local copy of `AdventureWorksDW2022`.
- Google Colab or a browser to view the learning material.

### Important setup reminder

The SQL examples must run against the local SQL Server database. Before starting, confirm that the connection is using `AdventureWorksDW2022`. The actual server or instance name depends on each learner's local installation.

## Core SQL Skills

### 1. Database exploration and metadata

Learn to inspect an unfamiliar database rather than relying on assumptions. Explore schemas, tables, columns, data types, row counts, and foreign key relationships through SQL Server system catalog views.

### 2. Querying and data preparation

Use `SELECT`, aliases, calculated columns, `WHERE`, `DISTINCT`, `TOP`, and `ORDER BY` to retrieve the required data. Apply string, numeric, date, conversion, and `NULL`-handling functions to create business-friendly fields.

### 3. Aggregation and analytical joins

Summarize sales using `COUNT`, `SUM`, `AVG`, `MIN`, and `MAX`. Group results by territory, year, month, or product. Combine fact and dimension tables using verified key relationships, and investigate row-count changes caused by joins.

### 4. Reusable and advanced queries

Use subqueries and CTEs to organize multi-step analysis. Apply `UNION` and `UNION ALL` to combine compatible result sets. Use window functions such as `ROW_NUMBER`, `RANK`, `DENSE_RANK`, `LAG`, and `LEAD` to rank records and compare performance without collapsing detail rows.

### 5. Business rules and data quality

Translate business conditions into `CASE` expressions and conditional aggregations. Profile missing values, investigate duplicate candidate keys, identify unmatched dimension keys, and reconcile output totals.

## Practical Exercises

The notebook includes structured practice after the main learning sections:

1. **Classify Database Objects** — identify the role of common database objects.
2. **Build a Source Inventory** — inspect the database structure and metadata.
3. **Write the First Sales Query** — retrieve and interpret sales records.
4. **Filter a Sales Population** — apply conditions, handle missing ship dates, and return the highest sales records.
5. **Create Business-Friendly Fields** — combine customer names, extract date parts, calculate shipping duration, and convert values.
6. **Build a Sales Performance Summary** — calculate totals and compare performance across territories and years.
7. **Build an Analytical Sales Query** — join sales to customer, product, and territory dimensions.
8. **Create Reusable Analytical Queries** — use subqueries, CTEs, and set operators.
9. **Rank and Compare Performance** — apply ranking functions, `LAG`, and running totals.
10. **Create Business Categories** — classify sales and calculate conditional metrics.
11. **Build a Data Quality Report** — check row counts, missing values, duplicate candidates, and unmatched keys.
12. **Prepare the Source Extract Package** — export and validate four CSV files.

## Integrated Practical Challenge — Adventure Works Sales Intelligence

### Business objective

Prepare a reliable sales dataset that enables the business team to understand performance across customers, products, dates, and sales territories.

### Required tasks

- Explore the source database and identify the relevant tables, columns, and relationships.
- Profile sales records, distinct orders, customers, products, sales values, and missing ship dates.
- Build a joined sales dataset using the appropriate dimension tables.
- Analyze sales by territory, product category, and month.
- Rank products and compare monthly sales with the previous month.
- Validate row counts, candidate sales-line uniqueness, unmatched dimension keys, and sales totals.
- Prepare the source extracts and document their metadata.

### Required output files

Export the following CSV files from SQL query results:

| File | Source content |
|---|---|
| `sales_order_lines.csv` | Sales-line identifiers, dates, keys, quantities, and sales measures |
| `customers.csv` | Customer identifiers and selected customer attributes |
| `products.csv` | Product identifiers, category references, and selected product attributes |
| `territories.csv` | Sales territory identifiers and descriptive attributes |

Record the source query or table, row count, column names, filters, extraction date, and whether a header row is included. Keep the original exports unchanged after validation.

### Acceptance criteria

The challenge is complete when:

- All queries execute successfully against `AdventureWorksDW2022`.
- Output columns have clear names and appropriate data types.
- Joins use verified relationship keys.
- Row counts and sales totals are checked before and after joins.
- Data quality checks are executed and their outcomes are documented.
- All four CSV files are exported and reconciled with the SQL query results.

## Readiness Checklist

- [ ] Explain the difference between a database, DBMS, and RDBMS.
- [ ] Identify schemas, tables, columns, data types, keys, and relationships.
- [ ] Connect to SQL Server through the VS Code MSSQL extension.
- [ ] Inspect tables, columns, row counts, and foreign key metadata.
- [ ] Retrieve, filter, sort, and transform data with T-SQL.
- [ ] Handle `NULL` values correctly.
- [ ] Use aggregate functions, `GROUP BY`, and `HAVING`.
- [ ] Join fact and dimension tables and explain join cardinality.
- [ ] Build subqueries and CTEs.
- [ ] Apply window functions for ranking and period comparisons.
- [ ] Implement business logic with `CASE`.
- [ ] Validate duplicates, missing values, referential integrity, and totals.
- [ ] Export documented datasets for downstream processing.

## Key Takeaways

- Understanding the source schema is an essential first step in data engineering.
- SQL is used to retrieve, combine, transform, validate, and summarize relational data.
- A correct join must respect the relationship keys and expected row grain.
- Aggregations summarize groups, while window functions retain individual rows.
- Data quality validation should be part of extraction, not an afterthought.
- A reliable extract has a defined grain, selected columns, consistent data types, and validation evidence.

## Technical References

- [Microsoft Learn — SELECT (Transact-SQL)](https://learn.microsoft.com/en-us/sql/t-sql/queries/select-transact-sql?view=sql-server-ver17)
- [Microsoft Learn — GROUP BY (Transact-SQL)](https://learn.microsoft.com/en-us/sql/t-sql/queries/select-group-by-transact-sql?view=sql-server-ver17)
- [Microsoft Learn — SELECT Examples (Transact-SQL)](https://learn.microsoft.com/en-us/sql/t-sql/queries/select-examples-transact-sql?view=sql-server-ver17)
- [Microsoft Learn — MSSQL extension for Visual Studio Code](https://learn.microsoft.com/en-us/sql/tools/visual-studio-code-extensions/mssql/mssql-extension-visual-studio-code)
- [Microsoft Learn — AdventureWorks sample databases](https://learn.microsoft.com/en-us/sql/samples/adventureworks-install-configure)

---

**Next unit:** DE 02 — Data Warehousing & Dimensional Modeling
