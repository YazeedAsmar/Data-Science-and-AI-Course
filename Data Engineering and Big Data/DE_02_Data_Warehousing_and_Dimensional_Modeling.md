# DE 02 — Data Warehousing & Dimensional Modeling

[![Open in Google Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/drive/13QyPjnYXIkHHYXwsNqUGiZuxZnvI1tVc?usp=sharing)

**Program:** Data Science & AI  
**Stage:** Stage 3 — Data Engineering & Big Data  
**Unit:** DE 02  
**Environment:** Microsoft SQL Server 2025 · AdventureWorksDW2022 · VS Code MSSQL Extension  
**Level:** Intermediate  
**Language:** English

---

## Overview

This unit introduces the principles of Data Warehousing and Dimensional Modeling through the `AdventureWorksDW2022` analytical database.

Learners build on the relational database and SQL concepts from DE 01. They examine an existing dimensional warehouse, identify its fact and dimension tables, understand grain and measures, explore schema patterns, and validate analytical relationships.

The unit also includes an applied workshop in which learners design and build a small, supplementary Returns analytical model. This workshop is separate from the supplied AdventureWorksDW2022 database and does not modify or replace it.

## Business Context

Adventure Works needs reliable analytical data to understand sales performance across customers, products, dates, promotions, currencies, and sales territories.

A data warehouse provides integrated and historical data structures that support consistent reporting, analysis, and decision-making.

The existing warehouse used in this unit is:

`AdventureWorksDW2022`

Its principal sales fact table is:

`dbo.FactInternetSales`

The fact table is connected to dimensions including:

- `dbo.DimCustomer`
- `dbo.DimProduct`
- `dbo.DimDate`
- `dbo.DimPromotion`
- `dbo.DimCurrency`
- `dbo.DimSalesTerritory`

Related dimensions also include geography, product subcategory, and product category.

## Learning Outcomes

By the end of this unit, learners will be able to:

- Explain the purpose of a data warehouse and distinguish analytical workloads from transactional workloads.
- Describe the main logical layers of a modern data warehouse architecture.
- Identify fact tables, dimension tables, measures, attributes, and keys in an existing warehouse.
- Define and validate fact-table grain.
- Distinguish transaction, periodic snapshot, and accumulating snapshot fact tables.
- Classify measures as additive, semi-additive, or non-additive.
- Explain natural keys, surrogate keys, conformed dimensions, and role-playing dimensions.
- Interpret Star Schema and Snowflake Schema structures and their trade-offs.
- Explain the purpose of date dimensions and Slowly Changing Dimensions.
- Explore AdventureWorksDW2022 using SQL.
- Design a small dimensional model for an additional business process.
- Validate grain, key uniqueness, referential integrity, and aggregation correctness.

## Notebook Roadmap

| Section | Topic |
|---|---|
| 1 | From Relational Databases to Data Warehousing |
| 2 | OLTP and OLAP Workloads |
| 3 | Data Warehouse Architecture |
| 4 | Dimensional Modeling and the Four-Step Design Process |
| 5 | Fact Tables, Grain, and Measures |
| 6 | Dimension Tables and Keys |
| 7 | Star Schema and Snowflake Schema |
| 8 | Date Dimensions and Role-Playing Dimensions |
| 9 | Slowly Changing Dimensions |
| 10 | Explore the AdventureWorksDW2022 Model |
| 11 | Query and Validate the Existing Dimensional Model |
| 12 | Applied Workshop — Design an Analytical Returns Model |
| 13 | Unit Review and Practical Challenge |

---

# 1. From Relational Databases to Data Warehousing

## Operational Data vs. Analytical Data

Operational applications manage day-to-day business activities such as orders, payments, customer updates, and inventory changes.

Analytical systems organize data to answer questions across business activities and over time, such as:

- How did sales change by product category over several years?
- Which customer groups generated the highest revenue?
- How does performance differ by sales territory?
- How long does it take orders to move from order date to ship date?

A data warehouse integrates and organizes data for analysis, reporting, and decision support.

## Why a Data Warehouse Is Needed

A warehouse can provide:

- Integrated data from relevant sources.
- Consistent business definitions.
- Historical context.
- Structures optimized for analytical queries.
- A governed foundation for reporting and downstream data products.

## Practical Activity

Identify the candidate fact table and dimensions required to answer business questions such as:

- Sales by product category.
- Sales by customer.
- Sales by territory.
- Sales by promotion.
- Sales by currency.

Before writing a query, confirm the required objects exist in the database.

---

# 2. OLTP and OLAP Workloads

| Characteristic | OLTP | OLAP |
|---|---|---|
| Primary purpose | Run business operations | Support analysis and decisions |
| Typical operations | Insert, update, delete, lookup | Scan, join, aggregate, compare |
| Data focus | Current operational state | Integrated and historical context |
| Query pattern | Short, selective transactions | Complex analytical queries |
| Data model tendency | Often normalized | Often dimensional |
| Typical users | Applications and operational teams | Analysts, BI teams, decision-makers |

These are common design tendencies rather than absolute rules. Modern platforms may support hybrid workloads.

**Important:** `AdventureWorksDW2022` is an analytical warehouse. `FactInternetSales` is a warehouse fact table—not the original transactional sales-order application table.

## Practical Exercise

Classify business activities as OLTP or OLAP, then identify the freshness and consistency requirements of selected activities.

---

# 3. Data Warehouse Architecture

The unit introduces a logical warehouse architecture:

```text
Operational Systems / Files / APIs
                |
                v
          Data Ingestion
                |
                v
       Raw / Landing Storage
                |
                v
      Staging / Integration
                |
                v
      Curated Data Warehouse
                |
                v
       BI / Analytics / ML
```

### Architecture Layers

| Layer | Purpose |
|---|---|
| Source | Operational systems, files, APIs, external providers |
| Ingestion | Transfer data into the platform |
| Raw / Landing | Retain received data and source metadata |
| Staging / Integration | Standardize, validate, deduplicate, resolve keys, and integrate |
| Curated Warehouse | Governed fact and dimension structures |
| Consumption | BI reports, analytical queries, applications, and ML workflows |

**Architecture vs. Data Model:** Architecture describes components and data movement. Dimensional modeling describes how analytical data is organized into facts and dimensions.

## Practical Activity

Map the existing AdventureWorksDW2022 environment to the logical warehouse concepts and identify what can be observed directly versus what is conceptual.

---

# 4. Dimensional Modeling

Dimensional modeling organizes analytical data around business processes and the questions users need to answer.

## Four-Step Design Process

1. **Select the business process.**
2. **Declare the grain.**
3. **Identify the dimensions.**
4. **Identify the facts.**

The grain is the most important design decision because it defines what one row in the fact table represents.

## Practical Exercise

For a selected business process, declare the grain in one clear sentence before identifying measures or dimensions.

---

# 5. Fact Tables, Grain, and Measures

## Fact Tables

Fact tables store measurable business events or states and connect them to dimensions using keys.

### Fact Table Types

| Type | Purpose |
|---|---|
| Transaction Fact | Records individual business events at a defined grain |
| Periodic Snapshot | Records a state or measurement at regular intervals |
| Accumulating Snapshot | Tracks a process with milestones that are updated over time |

## Measures

Measures describe numerical business activity.

| Measure type | Meaning |
|---|---|
| Additive | Can be summed across all relevant dimensions |
| Semi-additive | Can be summed across some dimensions but not others |
| Non-additive | Cannot be meaningfully summed directly |

The unit discusses measure aggregation behavior and the importance of matching calculations to business meaning.

## Factless Fact Tables

Factless fact tables record events or relationships without traditional numerical measures. They can still support counting and analysis.

## Practical Exercise

Classify AdventureWorks measures and explain why some measures should not be summed across every dimension.

---

# 6. Dimension Tables and Keys

Dimension tables provide descriptive context for facts.

## Key Concepts

| Concept | Description |
|---|---|
| Natural Key | A business identifier originating from a source system |
| Surrogate Key | A warehouse-generated identifier used to manage dimensional relationships |
| Dimension Attribute | A descriptive field used for filtering, grouping, or reporting |
| Special Dimension Member | A controlled member used to represent situations such as unknown or missing dimension context |
| Referential Integrity | Ensures fact keys resolve to the appropriate dimension records |

## Practical Exercise

Inspect dimension keys in AdventureWorksDW2022 and identify business keys, surrogate keys, attributes, and relationships.

---

# 7. Star Schema and Snowflake Schema

## Star Schema

A Star Schema typically connects a central fact table directly to denormalized dimensions.

Benefits commonly include:

- Simpler analytical queries.
- Fewer joins.
- Easy navigation for BI users.
- Clear business-oriented structures.

## Snowflake Schema

A Snowflake Schema normalizes some dimension hierarchies into related tables.

Potential benefits:

- Reduced attribute duplication.
- More explicit hierarchy structures.

Potential trade-offs:

- More joins.
- More complex query navigation.

## Additional Concepts

- **Role-Playing Dimensions:** One dimension can serve multiple roles in a fact table, such as Order Date, Ship Date, and Due Date.
- **Conformed Dimensions:** Shared dimensions provide consistent definitions across multiple fact tables or business processes.

## Practical Exercise

Analyze the AdventureWorks Product hierarchy and compare its structure with a denormalized Star Schema design.

---

# 8. Date Dimensions and Role-Playing Dimensions

Date dimensions provide reusable calendar and business attributes for analytical queries.

Typical attributes may include:

- Calendar year.
- Month number and name.
- Quarter.
- Day of week.
- Fiscal attributes.

The unit inspects the AdventureWorks date dimension, explores date roles in the fact table, and discusses date key design.

## Practical Exercise

Analyze sales by different date roles and explain how the same date dimension can support multiple business interpretations.

---

# 9. Slowly Changing Dimensions (SCD)

Dimension attributes may change over time. Slowly Changing Dimensions define how those changes are handled.

## Type 1

Overwrites the previous attribute value. Historical values are not preserved.

## Type 2

Creates a new dimension record when a tracked attribute changes, preserving history through separate versions.

| Characteristic | SCD Type 1 | SCD Type 2 |
|---|---|---|
| Historical value | Overwritten | Preserved |
| New row | Usually no | Yes |
| Historical analysis | Limited | Supported |
| Use case | Correct or replace current value | Track attribute changes over time |

The notebook includes a controlled Type 2 example and a query to identify the dimension version valid for a given date.

## Practical Exercise

Implement and inspect a Type 2 scenario, then explain how a fact record should resolve to the dimension version applicable at the event date.

---

# 10. Explore AdventureWorksDW2022

Learners inspect the existing dimensional model using SQL.

Topics include:

- Confirming the main sales tables.
- Inspecting the fact table.
- Inspecting dimension tables.
- Exploring the Product hierarchy.
- Interpreting the existing model.

## Practical Activity — Model Inventory

Produce an inventory of the existing model containing:

- Table name.
- Table role.
- Business process.
- Grain.
- Keys.
- Dimensions.
- Measures.
- Relevant hierarchies.

---

# 11. Query and Validate the Existing Dimensional Model

The unit uses SQL to validate and analyze the AdventureWorksDW2022 model.

## Validation Topics

- Validate candidate fact-table grain.
- Validate dimension key uniqueness.
- Validate fact-to-dimension references.
- Identify potential unmatched keys.
- Avoid double-counting at the wrong grain.

## Analytical Queries

Learners build queries to analyze:

- Sales by Product Category.
- Sales by Month.
- Sales by Customer and Territory.

The unit emphasizes that correct aggregation depends on understanding the fact-table grain and relationships.

## Practical Exercise — Warehouse Performance Report

Build a short analytical report using the existing dimensional model and validate the results before interpreting them.

---

# 12. Applied Workshop — Design an Analytical Returns Model

## Business Requirement

Design a small dimensional model for a Returns business process.

**Declared grain:** One row per return transaction line.

Candidate dimensions:

- Return Date.
- Customer.
- Product.
- Sales Territory.
- Return Reason.

Candidate measures:

- Returned Quantity.
- Refund Amount.

The workshop creates a supplementary example using temporary SQL tables. It is independent of the supplied AdventureWorksDW2022 database.

## Workshop Workflow

1. Define the business process and grain.
2. Create a small source dataset.
3. Validate the declared grain.
4. Create a Return Reason dimension.
5. Create Customer, Product, Territory, and Date dimension structures.
6. Resolve dimension keys.
7. Build the fact table.
8. Validate the model.
9. Analyze returns.

## Model Validation

The workshop checks:

- Source and fact row counts.
- Duplicate return-line identifiers.
- Dimension lookup resolution.
- Key consistency.
- Refund reconciliation.

## Analytical Questions

Learners analyze:

- Returned quantity and refund amount by return reason.
- Returned quantity and refund amount by year and month.

## Practical Challenge — Extend the Returns Model

- Add a new return reason.
- Reload and verify the dimension.
- Add return lines for existing customers and products.
- Validate grain.
- Calculate returned quantity and refund amount by territory.
- Calculate return count by month.
- Reconcile source and fact refund totals.
- Produce a model inventory.

**Acceptance Criteria:** The fact table must preserve the declared return-line grain, dimension lookups must resolve, and source and fact totals must reconcile.

---

# 13. Unit Review & Practical Challenge

Review both the existing AdventureWorksDW2022 model and the supplementary Returns model.

Tasks include:

1. Identify the business process represented by each fact table.
2. State each fact-table grain.
3. List dimensions and measures.
4. Classify measure aggregation behavior.
5. Identify natural and surrogate keys.
6. Explain the Product hierarchy.
7. Explain the three date roles in `FactInternetSales`.
8. Validate fact-to-dimension relationships.
9. Compare the existing Product hierarchy with a Star Schema design.
10. Explain when SCD Type 1 and Type 2 are appropriate.

## Readiness Checklist

- [ ] Distinguish OLTP and OLAP workloads.
- [ ] Explain the purpose of a data warehouse.
- [ ] Describe the logical warehouse architecture.
- [ ] Select a business process and declare grain.
- [ ] Identify facts, dimensions, and measures.
- [ ] Classify additive, semi-additive, and non-additive measures.
- [ ] Explain natural keys and surrogate keys.
- [ ] Interpret Star Schema and Snowflake Schema.
- [ ] Explain role-playing and conformed dimensions.
- [ ] Explain date dimensions and SCD Type 1 and Type 2.
- [ ] Analyze AdventureWorksDW2022.
- [ ] Validate grain, uniqueness, referential integrity, and aggregation.
- [ ] Design and validate a supplementary dimensional model.

## Key Takeaways

1. A data warehouse organizes integrated data for analytical use.
2. OLTP supports operations; OLAP supports analysis.
3. Dimensional modeling starts with a business process and a clearly declared grain.
4. Fact tables represent measurable events or states; dimensions provide descriptive context.
5. Measure aggregation must reflect business meaning.
6. Surrogate keys support warehouse integration and historical dimension management.
7. Star and Snowflake schemas are different dimensional design choices.
8. Role-playing dimensions allow one dimension to serve multiple business roles.
9. Slowly Changing Dimensions manage attribute history.
10. Models should be validated for grain, uniqueness, referential integrity, and correct aggregation.

## Prerequisites

- Completion of DE 01 — Database Fundamentals and SQL for Data Engineering.
- SQL basics: SELECT, JOIN, GROUP BY, filtering, and aggregation.
- Access to Microsoft SQL Server 2025.
- A restored local copy of `AdventureWorksDW2022`.
- VS Code with the Microsoft MSSQL extension.

## Tools

- Microsoft SQL Server 2025
- AdventureWorksDW2022
- Visual Studio Code
- Microsoft MSSQL Extension
- SQL

## References

- [Microsoft Learn — Dimensional Modeling Overview](https://learn.microsoft.com/en-us/fabric/data-warehouse/dimensional-modeling-overview)
- [Microsoft Learn — Modeling Fact Tables](https://learn.microsoft.com/en-us/fabric/data-warehouse/dimensional-modeling-fact-tables)
- [Microsoft Learn — Modeling Dimension Tables](https://learn.microsoft.com/en-us/fabric/data-warehouse/dimensional-modeling-dimension-tables)
- [Microsoft Learn — Loading Dimensional Model Tables](https://learn.microsoft.com/en-us/fabric/data-warehouse/dimensional-modeling-load-tables)
- [Microsoft Learn — Star Schema Guidance](https://learn.microsoft.com/en-us/power-bi/guidance/star-schema)
- [Kimball Group — Dimensional Modeling Techniques](https://www.kimballgroup.com/data-warehouse-business-intelligence-resources/kimball-techniques/dimensional-modeling-techniques/)

---

**End of DE 02 — Data Warehousing & Dimensional Modeling**
