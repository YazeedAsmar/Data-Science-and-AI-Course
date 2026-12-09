# DE 06 — Apache Airflow & Workflow Orchestration

[![Open in Google Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/drive/1SPCxQOSwUPq4g0qlNcmE3fz1SFDtoRNh?usp=sharing)

**Stage 3: Data Engineering & Big Data | Data Science & AI Program**

---

## Overview

This unit introduces **Apache Airflow** as a workflow orchestration platform for coordinating data engineering pipelines. It explains how workflows are represented as Python-based Directed Acyclic Graphs (DAGs), how tasks depend on one another, and how Airflow supports scheduling, retries, monitoring, and operational recovery.

The unit uses the AdventureWorks business context to connect orchestration with the skills developed in previous modules: SQL, dimensional modeling, Python-based ingestion, ETL/ELT pipelines, and Apache Spark.

The practical focus is on understanding DAG structure, designing task dependencies, authoring workflows with the Airflow 3 TaskFlow API, interpreting schedules and data intervals, and planning for reliable operation.

**Business objective:** Design, validate, and operate a maintainable workflow that coordinates data pipeline tasks and makes execution observable and recoverable.

## Learning Outcomes

By the end of this unit, you should be able to:

- Explain workflow orchestration and its role in data engineering.
- Distinguish orchestration from data processing and general automation.
- Describe Apache Airflow's architecture and main components.
- Explain DAGs, DAG runs, tasks, task instances, and dependencies.
- Build DAGs using the Airflow 3 TaskFlow API.
- Define sequential and parallel task dependencies.
- Configure schedules, start dates, catchup, and data intervals.
- Explain logical dates and the relationship between schedules and processing intervals.
- Configure retries, execution timeouts, and failure behaviour.
- Explain idempotency, reruns, and backfills.
- Use XCom for small metadata exchange and distinguish it from durable data storage.
- Explain the roles of Params, Variables, Connections, Operators, and Sensors.
- Monitor DAG runs, inspect task logs, and investigate failures.
- Test DAG parsing and task logic before deployment.
- Orchestrate a practical AdventureWorks data workflow.

## Table of Contents

1. [Workflow Orchestration Fundamentals](#1-workflow-orchestration-fundamentals)
2. [Introduction to Apache Airflow](#2-introduction-to-apache-airflow)
3. [Airflow Architecture](#3-airflow-architecture)
4. [DAGs, Tasks, and Dependencies](#4-dags-tasks-and-dependencies)
5. [Authoring DAGs with the TaskFlow API](#5-authoring-dags-with-the-taskflow-api)
6. [Scheduling and Data Intervals](#6-scheduling-and-data-intervals)
7. [Retries, Timeouts, and Failure Handling](#7-retries-timeouts-and-failure-handling)
8. [Monitoring, Logs, and Operational Practices](#8-monitoring-logs-and-operational-practices)
9. [Testing and Deployment Environments](#9-testing-and-deployment-environments)
10. [Practical Exercise: Define Task Inputs and Outputs](#10-practical-exercise-define-task-inputs-and-outputs)

---

## Connection to Previous Units

| Unit | Main focus | Contribution to this unit |
|---|---|---|
| DE 01 — Database Fundamentals & SQL | Relational data retrieval | Source data and SQL foundations |
| DE 02 — Data Warehousing & Dimensional Modeling | Facts, dimensions, and grain | Analytical data requirements |
| DE 03 — Python Data Ingestion & API Integration | File and API extraction | Source acquisition tasks |
| DE 04 — ETL, ELT & Incremental Data Pipelines | Repeatable data processing | Pipeline logic to coordinate |
| DE 05 — Apache Spark & Big Data Fundamentals | Distributed data processing | Scalable processing tasks |
| **DE 06 — Apache Airflow & Workflow Orchestration** | Scheduling and coordination | Reliable end-to-end workflow execution |

Airflow coordinates when tasks run and how they depend on one another. It does not replace the Python, SQL, or Spark processing logic developed in the previous units.

## 1. Workflow Orchestration Fundamentals

### What Is a Workflow?

A workflow is a sequence or graph of activities that work together to achieve an outcome. A data workflow may extract source data, validate it, clean and transform it, load curated outputs, run quality checks, and publish results.

### What Is Workflow Orchestration?

Orchestration coordinates tasks across a process. It manages dependencies, execution order, schedules, retries, and operational visibility. It helps answer:

- What must run first?
- Which tasks can run in parallel?
- When should a workflow run?
- What should happen when a task fails?

### Where Airflow Fits

A typical data workflow may contain these stages:

```text
Source Systems
      |
Data Ingestion
      |
Validation and Quality Checks
      |
Transformation (Python / SQL / Spark)
      |
Curated Data Storage
      |
BI / Analytics / Machine Learning
```

Airflow coordinates when these activities run and how they depend on one another. Spark, SQL engines, Python applications, and cloud services perform the actual processing.

## 2. Introduction to Apache Airflow

Apache Airflow is an open-source platform for developing, scheduling, and monitoring workflows. Workflows are defined as Python code, making them versionable, testable, and maintainable.

Common use cases include:

- Data ingestion
- ETL and ELT workflows
- SQL transformations
- Spark jobs
- Machine Learning workflows
- Scheduled batch processing

### What Airflow Is — and Is Not

**Airflow is:**
- A workflow orchestration platform.
- A scheduler and execution coordinator.
- A monitoring interface.
- An extensible framework for defining workflows as code.

**Airflow is not:**
- A database or data warehouse.
- A replacement for Apache Spark.
- A streaming engine designed to process every event continuously.

Use Airflow when work consists of identifiable tasks and dependencies that need scheduling, retries, and operational monitoring.

### Workflows as Code

DAGs are written in Python. This supports version control with Git, code review, collaboration, reusable patterns, automated testing, and controlled deployment.

## 3. Airflow Architecture

### Main Components

| Component | Responsibility |
|---|---|
| DAG Processor | Parses DAG files and makes DAG definitions available |
| Scheduler | Determines when tasks are ready and submits work |
| API Server | Provides the web interface and API |
| Metadata Database | Stores workflow and task state |
| Executor | Defines how task execution is managed |
| Workers / Task Runtime | Execute task code |

The exact deployment architecture depends on the executor and deployment configuration.

### High-Level Architecture

```text
DAG Python Files -> DAG Processor -> Metadata Database
                                      ^
                                      |
                                  Scheduler
                                      |
                                   Executor
                                      |
                                Task Execution

                  API Server / Web UI
                     Inspect / Trigger / Debug
```

Airflow 3 uses a more decoupled architecture than earlier versions, including a Task Execution API and a public Task SDK.

### DAG Run, Task, and Task Instance

- **DAG:** The workflow definition, including tasks and dependencies.
- **DAG Run:** One execution of a DAG for a particular run or data interval.
- **Task:** A unit of work defined in the DAG.
- **Task Instance:** A specific execution of a task within a DAG run.

A task definition can be reused across many DAG runs. Each run creates its own task instances and execution states.

## 4. DAGs, Tasks, and Dependencies

### What Is a DAG?

DAG means **Directed Acyclic Graph**:

- **Directed:** Dependencies have a direction.
- **Acyclic:** A dependency path cannot loop back to an earlier task.
- **Graph:** Tasks are nodes and dependencies are edges.

A DAG defines which tasks must complete before other tasks can begin.

### Sequential and Parallel Workflows

Sequential workflow:

```text
extract -> validate -> transform -> publish
```

Parallel workflow:

```text
              start
                |
             validate
                |
         +------+------+
         |             |
    sales_summary  customer_summary
         |             |
         +------+------+
                |
             publish
```

Independent tasks can run in parallel when dependencies allow and execution capacity is available.

### Defining Dependencies

```python
extract >> validate >> transform >> publish

validate >> [sales_summary, customer_summary]
[sales_summary, customer_summary] >> publish
```

The dependency graph describes execution order. Python statements in a DAG file are not simply a normal sequential script that executes all task functions during parsing.

## 5. Authoring DAGs with the TaskFlow API

### The TaskFlow API

TaskFlow defines tasks using Python functions and the `@task` decorator. In Airflow 3, DAG-authoring interfaces are available through the public `airflow.sdk` namespace.

The examples in this unit target the Airflow 3.x public interface. They are DAG source code intended for deployment to Airflow, not ordinary Python functions to execute directly in Colab.

### A Minimal DAG

```python
from datetime import datetime
from airflow.sdk import dag, task

@dag(
    dag_id="adventureworks_first_dag",
    start_date=datetime(2026, 1, 1),
    schedule=None
)
def adventureworks_first_dag():

    @task
    def start_pipeline():
        print("AdventureWorks pipeline started.")

    start_pipeline()

adventureworks_first_dag()
```

`@dag` defines the workflow, while `@task` turns a Python function into an Airflow task.

### A Multi-Task DAG

```python
from datetime import datetime
from airflow.sdk import dag, task

@dag(
    dag_id="adventureworks_sales_pipeline",
    start_date=datetime(2026, 1, 1),
    schedule="@daily"
)
def adventureworks_sales_pipeline():

    @task
    def extract_sales():
        print("Extracting sales data.")
        return {"source": "sales", "record_count": 1200}

    @task
    def validate_sales(metadata):
        if metadata["record_count"] == 0:
            raise ValueError("No sales records were received.")
        return metadata

    @task
    def transform_sales(metadata):
        print(f"Transforming {metadata['record_count']} records.")
        return {"processed_records": metadata["record_count"]}

    @task
    def publish_sales(result):
        print(f"Publishing {result['processed_records']} records.")

    source = extract_sales()
    validated = validate_sales(source)
    transformed = transform_sales(validated)
    publish_sales(transformed)

adventureworks_sales_pipeline()
```

TaskFlow establishes dependencies from values passed between task calls.

### Good Task Design

A good task has:

- A clear responsibility.
- Defined inputs and outputs.
- A manageable execution duration.
- Appropriate failure behaviour.
- Useful logs.

Avoid one enormous task for an entire workflow. Also avoid excessive tiny tasks that add unnecessary orchestration overhead.

### Practical Exercise — Define Task Inputs and Outputs

The notebook creates a small Pandas DataFrame to describe the inputs and outputs of a four-step workflow:

| Task | Input | Output |
|---|---|---|
| `extract_orders` | Operational source | Source file reference |
| `validate_orders` | Source reference | Validated file reference |
| `transform_orders` | Validated reference | Curated dataset reference |
| `publish_metrics` | Curated reference | Published status |

This exercise reinforces a key orchestration principle: tasks should exchange clear, lightweight references and metadata rather than moving large datasets through the orchestration layer.

## 6. Scheduling and Data Intervals

### Scheduling a DAG

Airflow supports cron expressions, preset schedules such as `@daily` and `@hourly`, timetable-based schedules, and event- or asset-driven patterns.

| Schedule | Meaning |
|---|---|
| `@hourly` | Run hourly |
| `@daily` | Run daily |
| `0 2 * * *` | Daily at 02:00 |
| `0 8 * * 1` | Every Monday at 08:00 |
| `None` | No automatic schedule |

Actual execution depends on timetable, timezone, data interval, and deployment configuration.

### Logical Date and Data Interval

A scheduled DAG run is associated with a logical date and a data interval. A daily run commonly processes the interval representing a particular day, and may execute after that interval has ended.

Use the interval supplied by Airflow rather than assuming that the current wall-clock date is the data date.

### Cron Examples

| Cron | Schedule |
|---|---|
| `0 0 * * *` | Every day at midnight |
| `0 6 * * *` | Every day at 06:00 |
| `30 8 * * 1-5` | Weekdays at 08:30 |
| `0 */4 * * *` | Every four hours |
| `0 9 1 * *` | First day of each month at 09:00 |

Confirm the deployment timezone and business timezone before relying on a schedule.

## 7. Retries, Timeouts, and Failure Handling

### Why Tasks Fail

Common causes include:

- Temporary network or service unavailability.
- Late source files.
- Database connection failures.
- Invalid input data.
- Resource exhaustion.
- Application bugs.

### Retry Configuration

Common settings include:

- `retries`: maximum retry attempts.
- `retry_delay`: delay between attempts.
- `execution_timeout`: maximum allowed task runtime.

```python
from datetime import timedelta

default_args = {
    "retries": 2,
    "retry_delay": timedelta(minutes=5),
    "execution_timeout": timedelta(minutes=10)
}
```

Retries help with transient failures; they do not fix invalid business logic or malformed source data.

The notebook also shows the beginning of a DAG configuration that applies `default_args`. Treat that cell as an incomplete illustrative fragment: it ends before a complete DAG function definition and should not be copied and executed as a standalone DAG.

## 8. Monitoring, Logs, and Operational Practices

### Airflow UI

The web interface helps operators:

- View DAGs.
- Pause or unpause workflows.
- Trigger runs.
- Inspect the graph.
- View task states.
- Open logs.
- Clear or rerun task instances.

### Common Task States

| State | Meaning |
|---|---|
| `scheduled` | Ready to be scheduled |
| `queued` | Waiting for an execution slot |
| `running` | Currently executing |
| `success` | Completed successfully |
| `failed` | Execution failed |
| `up_for_retry` | Waiting for a retry |
| `skipped` | Intentionally not executed |
| `upstream_failed` | A required upstream task failed |

Exact transitions depend on task configuration and trigger rules.

### Logs and Best Practices

Useful logs help identify the failed task, the point of failure, the input and configuration used, and whether an error was transient or deterministic.

Recommended practices:

- Keep tasks focused and independently understandable.
- Make data-writing tasks idempotent.
- Set retries and timeouts deliberately.
- Use connections or secrets backends for credentials.
- Pass references rather than large data through XCom.
- Use meaningful DAG and task identifiers.
- Monitor failures and data freshness.
- Version DAG code in source control.
- Test DAG definitions and critical task logic before deployment.

## 9. Testing and Deployment Environments

### Development, Testing, and Production

| Environment | Purpose |
|---|---|
| Development | Author and iterate on DAG code |
| Testing | Validate DAG parsing, task logic, and integrations |
| Production | Run scheduled workflows with monitoring and controlled access |

A notebook can help develop Python logic, but an Airflow deployment must provide the scheduler and execution environment.

### Recommended Cloud Classroom Approach

1. Use Colab to study concepts and write DAG source code.
2. Use a hosted Airflow deployment for the instructor-led UI demonstration.
3. For student execution, use a managed trial environment or a shared classroom deployment with appropriate permissions.
4. Keep credentials and cloud access controlled.
5. Explain trial limits and billing before students activate cloud resources.

The notebook mentions Astronomer Astro as a managed Airflow option. It requires account registration and has time and credit limits; it is not an unlimited free classroom service.

### Local Development Alternative

The official Airflow quick start supports local development using a compatible Python environment and:

```bash
airflow standalone
```

This starts local services for development and testing. It is not a production deployment. For this course, local installation is optional rather than a prerequisite.

### DAG Testing

A useful testing sequence includes:

1. Python syntax validation.
2. DAG import and parsing validation in Airflow.
3. Unit tests for task logic.
4. Task-level tests.
5. A complete DAG run with controlled data.
6. Verification of output counts and business totals.

---

## Environment and Tools

| Tool | Purpose |
|---|---|
| Python | Author DAG source code and task logic |
| Google Colab / Jupyter | Study concepts and validate ordinary Python logic |
| Apache Airflow 3.x | Define, schedule, execute, and monitor DAGs |
| Airflow TaskFlow API | Define DAGs and tasks using Python decorators |
| Astronomer Astro (optional) | Hosted Airflow environment for classroom demonstrations |
| Airflow Standalone (optional) | Local development and testing environment |

### Important Execution Boundary

Google Colab is an authoring and learning environment; it is **not** a persistent Airflow deployment or scheduler. A working Airflow environment requires services such as a scheduler, DAG processor, API server, metadata database, and task execution infrastructure.

The notebook contains conceptual explanations, DAG examples embedded in Markdown, and a small Pandas task-design exercise. It does not install or launch an Airflow deployment, execute the example DAGs, or demonstrate a live Airflow UI run.

## Scope and Coverage Notes

The learning outcomes and table of contents mention several concepts that are not developed as dedicated sections or practical exercises in the current notebook:

- **XCom:** mentioned in the learning outcomes and operational best practices, but no dedicated explanation or code example is provided.
- **Params and Variables:** listed in the learning outcomes and table of contents, but not explained or demonstrated.
- **Connections:** mentioned in the learning outcomes and operational practices, but no connection setup or usage example is included.
- **Operators and Sensors:** listed in the learning outcomes and table of contents, but no dedicated sections or code examples are present.
- **Catchup, idempotency, reruns, and backfills:** mentioned in the learning outcomes, but not developed as practical examples.
- **AdventureWorks Orchestration Workshop and Practical Challenge:** listed in the table of contents, but these sections are not present in the notebook body.

The notebook does contain a small task input/output design exercise, but it does not build or execute a complete AdventureWorks Airflow pipeline.

The table of contents lists sections 8 and 9 for XCom/configuration concepts and Operators/Sensors, while the body moves from section 7 to section 10. The README reflects the actual notebook content rather than presenting those listed topics as completed lessons.

## Recommended Study Approach

1. Start with the distinction between orchestration and processing.
2. Learn the DAG, DAG Run, task, and task instance terminology.
3. Trace the sequential and parallel dependency diagrams.
4. Read the minimal TaskFlow DAG and identify the DAG definition and task definition.
5. Trace how values passed between TaskFlow tasks establish dependencies.
6. Work through schedule presets, cron expressions, logical dates, and data intervals.
7. Review retry and timeout configuration and discuss which failures are transient.
8. Study task states, logs, and the testing sequence.
9. Complete the task-design exercise by defining clear inputs and outputs for each task.

## Completion Checklist

- [ ] I can explain workflow orchestration and how it differs from data processing.
- [ ] I can describe the main components of Airflow 3 architecture.
- [ ] I can distinguish a DAG, DAG Run, task, and task instance.
- [ ] I can read a DAG dependency graph.
- [ ] I can explain sequential and parallel task execution.
- [ ] I can identify the purpose of `@dag` and `@task`.
- [ ] I understand how TaskFlow passes values and establishes dependencies.
- [ ] I can interpret common schedule presets and cron expressions.
- [ ] I understand logical dates and data intervals at a conceptual level.
- [ ] I can explain retries and execution timeouts.
- [ ] I can interpret common task states and use logs to investigate failures.
- [ ] I understand why idempotency matters for reruns.
- [ ] I can describe a basic DAG testing and deployment workflow.
- [ ] I can define clear inputs and outputs for pipeline tasks.

## Key Takeaways

- Apache Airflow is a workflow orchestration platform, not a data-processing engine.
- A DAG describes tasks and their dependency relationships.
- TaskFlow allows developers to define tasks using Python functions and decorators.
- Passing task outputs to downstream tasks establishes dependencies.
- Independent tasks may run in parallel when resources are available.
- A schedule defines when DAG runs are created; logical dates and data intervals define the time period associated with a run.
- Retries are useful for transient failures, but they do not correct invalid data or faulty logic.
- Idempotency is important when tasks may be retried or rerun.
- Airflow's UI and logs support monitoring and troubleshooting.
- Colab can be used to author and study DAG code, but a separate Airflow environment is required to schedule and execute DAGs.
- Airflow coordinates tools such as Python, SQL, and Spark; it does not replace them.

## Technical References

- [Apache Airflow Documentation](https://airflow.apache.org/docs/)
- [Apache Airflow 3 Documentation](https://airflow.apache.org/docs/apache-airflow/stable/)
- [Airflow TaskFlow Tutorial](https://airflow.apache.org/docs/apache-airflow/stable/tutorial/taskflow.html)
- [Airflow DAG Runs and Data Intervals](https://airflow.apache.org/docs/apache-airflow/stable/core-concepts/dag-run.html)
- [Airflow CLI and Standalone](https://airflow.apache.org/docs/apache-airflow/stable/howto/usage-cli.html)
- [Astronomer Documentation](https://www.astronomer.io/docs/)
