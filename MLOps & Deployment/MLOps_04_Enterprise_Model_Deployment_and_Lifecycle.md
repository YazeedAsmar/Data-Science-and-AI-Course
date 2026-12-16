# MLOps 04 — Enterprise Model Deployment and Lifecycle Management

**MLOps & Deployment | Data Science and AI Course**

---

[![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/drive/1iES2HHWqcuiB2VPULBaz22hBiFK4gcyo?usp=sharing)

---

## Overview

This unit moves from running a model-serving application to designing and operating an enterprise AI service.

It begins with **Amazon Ergo-1.0** as a case study for understanding the deployment implications of a large open-weights Mixture-of-Experts model. The unit examines model specifications, parameter counts, context length, memory planning, quantization, distributed inference, and serving frameworks.

It then develops an enterprise deployment framework covering managed inference and self-hosting, Amazon Bedrock and Amazon SageMaker AI, reference architecture, release management, scaling, reliability, cost, security, governance, monitoring, continuous evaluation, and model retirement.

The focus is on the engineering and operational decisions required to move an AI model from experimentation into a managed production service.

## Learning Outcomes

By the end of this unit, you should be able to:

- Interpret an enterprise model card and identify deployment-relevant specifications.
- Explain the difference between open weights, open source, and managed model access.
- Assess how total parameters, active parameters, context length, and model architecture affect deployment.
- Compare managed inference with self-hosted model serving.
- Explain the roles of Amazon Bedrock and Amazon SageMaker AI.
- Design a high-level cloud architecture for an LLM application.
- Identify the main stages of a model release and lifecycle.
- Explain model versioning, evaluation gates, rollout strategies, rollback, and retirement.
- Identify infrastructure, security, privacy, cost, and governance considerations.
- Connect MLflow tracking and tracing to enterprise model operations.

## Table of Contents

1. [Enterprise Model Deployment](#1-enterprise-model-deployment)
2. [Amazon Ergo-1.0: Model Profile](#2-amazon-ergo-10-model-profile)
3. [Understanding Ergo's Architecture and Resource Requirements](#3-understanding-ergos-architecture-and-resource-requirements)
4. [Managed Inference vs Self-Hosting](#4-managed-inference-vs-self-hosting)
5. [Amazon Bedrock and SageMaker AI](#5-amazon-bedrock-and-sagemaker-ai)
6. [Enterprise Deployment Architecture](#6-enterprise-deployment-architecture)
7. [Cloud Deployment Lifecycle](#7-cloud-deployment-lifecycle)
8. [Model Release and Version Management](#8-model-release-and-version-management)
9. [Scaling, Reliability, and Cost Management](#9-scaling-reliability-and-cost-management)
10. [Security, Privacy, and Governance](#10-security-privacy-and-governance)
11. [Production Monitoring and Continuous Improvement](#11-production-monitoring-and-continuous-improvement)
12. [Model Retirement and Lifecycle Review](#12-model-retirement-and-lifecycle-review)
13. [Review and Further Reading](#13-review-and-further-reading)

---

## 1. Enterprise Model Deployment

### From a Local Service to an Enterprise Platform

A local model-serving application is a useful foundation, but an enterprise service must address more than whether a model can return a response.

The deployment design must account for:

- Concurrent users and request volume.
- Availability and recovery objectives.
- Data residency and confidentiality.
- Authentication and authorization.
- Network segmentation.
- Compute capacity and hardware availability.
- Usage-based or provisioned infrastructure costs.
- Monitoring, incident response, and audit requirements.
- Model updates and rollback.
- Ownership across engineering, security, platform, and business teams.

A model that performs well in a local experiment is not automatically ready for production.

### Deployment Is an Architecture Decision

The unit compares two principal deployment approaches:

| Decision area | Managed inference | Self-hosted inference |
|---|---|---|
| Infrastructure operations | Mostly handled by provider | Organization manages compute and runtime |
| Model control | Depends on provider offering | Greater control over runtime and model files |
| Scaling | Provider capabilities and configuration | Designed and operated by the organization |
| Hardware selection | Usually abstracted or service-defined | Direct responsibility |
| Customization | Depends on supported options | Can support custom serving and model modifications |
| Operational responsibility | Shared with cloud provider | More responsibility on the organization |
| Cost model | Per-token, request, or provisioned capacity | Compute, storage, network, and operations |

The right choice depends on workload, compliance, model size, latency, cost, engineering capability, and control requirements.

## 2. Amazon Ergo-1.0: Model Profile

The unit uses Amazon Ergo-1.0 as a case study for understanding the deployment requirements of a large open-weights model.

The notebook describes Ergo as a Mixture-of-Experts (MoE) transformer designed for software engineering, agentic workflows, and complex professional tasks.

### Model Specifications

The specifications documented in the notebook are:

| Specification | Amazon Ergo-1.0 |
|---|---|
| Model architecture | Mixture-of-Experts transformer |
| Total parameters | 1.1 trillion |
| Active parameters per token | 55 billion |
| Context window | 1 million tokens |
| Maximum output | 128K tokens |
| Input modality | Text |
| Output modality | Text |
| Primary focus | Software engineering and agentic workflows |
| Model availability | Amazon Bedrock and downloadable open weights |
| License | Amazon Ergo Open-Weights License |

The notebook distinguishes total parameters from active parameters. In an MoE architecture, only selected experts are activated for a given token. However, the complete model weights still need to be stored and made available to the inference system.

The notebook identifies the Amazon Ergo Open-Weights License and emphasizes that open weights do not remove license, acceptable-use, or commercial-distribution obligations.

## 3. Understanding Ergo's Architecture and Resource Requirements

### Mixture-of-Experts Architecture

A Mixture-of-Experts model contains multiple expert subnetworks and a routing mechanism that selects which experts process each token.

```text
                 Input Token
                      |
                Router / Gate
                      |
          +-----------+-----------+
          |           |           |
       Expert A    Expert B    Expert C
          |           |           |
          +-----------+-----------+
                      |
                Combined Output
```

The router selects a subset of experts for computation. This can reduce the computation performed per token compared with activating every parameter in a dense model of similar total size.

### Total Parameters vs Active Parameters

The notebook separates two infrastructure questions:

1. How much model data must the serving infrastructure store or access?
2. How much computation is performed for each token?

Total parameters are relevant to weight storage. Active parameters per token help explain computation. A model with 1.1 trillion total parameters is not equivalent to a dense 55-billion-parameter model for memory planning simply because 55 billion parameters are active per token.

### Why Context Length Matters

A larger context window can support long documents, large codebases, and extended agent workflows. Long contexts also increase serving demands because the runtime must manage the key-value (KV) cache and other intermediate state.

Memory requirements are affected by:

- Context length.
- Number of concurrent sequences.
- Batch size.
- Model architecture and attention implementation.
- Precision and cache data type.
- Runtime optimizations.

The notebook cautions that a one-million-token context specification does not guarantee that every self-hosted deployment can serve a request of that size with modest hardware.

### Weight Memory: First-Order Estimate

The unit uses the following simplified estimate:

\[
\text{Weight storage} \approx
\text{Parameter count} \times \text{Bytes per parameter}
\]

For illustration, using 1.1 trillion parameters:

| Weight representation | Approximate raw storage |
|---|---:|
| 16-bit | 2.2 TB |
| 8-bit | 1.1 TB |
| 4-bit | 550 GB |

These are arithmetic estimates, not verified checkpoint sizes or deployment recommendations. Actual requirements depend on the published checkpoint, quantization method, sharding, metadata, runtime format, and serving implementation. Runtime memory must also account for caches, activations, communication buffers, and concurrent requests.

### Hardware Planning

A realistic infrastructure assessment should consider:

- Accelerator memory.
- Accelerator interconnect.
- CPU and system RAM.
- Model storage and loading speed.
- Network bandwidth.
- Context capacity and concurrency.
- Throughput targets.
- Availability and failure recovery.

The notebook introduces quantization and distributed inference as approaches that may change memory and performance characteristics, while emphasizing the need for representative benchmarking.

### Serving Frameworks

| Framework / Service | Role |
|---|---|
| vLLM | High-throughput LLM inference and serving |
| SGLang | LLM serving and execution framework |
| Amazon Bedrock | Managed model access and inference |
| Amazon SageMaker AI | Model development, customization, and managed deployment |

The notebook notes that the exact framework, model release, license, hardware, and serving configuration must be checked before deployment.

## 4. Managed Inference vs Self-Hosting

### Managed Inference

With managed inference, an application calls a model through a provider API while the provider operates the underlying model-serving infrastructure.

The application team remains responsible for prompt design, request handling, application security, evaluation, usage controls, and business-level monitoring.

### Self-Hosted Inference

With self-hosting, the organization obtains the model weights and operates the serving environment.

This provides more direct control over runtime and deployment topology, but the organization takes on responsibility for infrastructure, scaling, security, updates, reliability, and model evaluation.

### Decision Matrix

| Requirement | Managed inference | Self-hosted |
|---|---|---|
| Avoid operating model infrastructure | Strong fit | Weak fit |
| Control the runtime environment | Limited by provider | Strong fit |
| Use custom serving components | Depends on service | Strong fit |
| Avoid purchasing accelerator infrastructure | Strong fit | Not necessarily |
| Control model files and deployment topology | Depends on service | Strong fit |
| Rapid initial integration | Often simpler | Requires infrastructure work |
| Dedicated capacity and predictable workload | Depends on offering | Can be engineered |
| Internal network-only deployment | Depends on service architecture | Can be designed for it |

Neither approach is automatically more secure or less expensive. The result depends on configuration, workload, operational maturity, and contractual requirements.

### Amazon Ergo Deployment Paths

**Path A — Amazon Bedrock**

- Invoke Ergo through the Bedrock runtime API.
- Use provider-managed inference infrastructure.
- Apply IAM permissions and supported inference controls.
- Review supported API operations and regional inference profiles.
- Pay according to the applicable service pricing and usage model.

**Path B — Self-hosted weights**

- Obtain the weights from the official model repository.
- Review the model card, license, and acceptable use policy.
- Select a compatible serving framework such as vLLM or SGLang.
- Plan accelerator capacity, storage, networking, and runtime configuration.
- Implement monitoring, security controls, and model evaluation.
- Operate and maintain the deployment.

The open-weights release provides deployment flexibility; it does not provide a managed production environment for self-hosted customers.

## 5. Amazon Bedrock and SageMaker AI

### Amazon Bedrock

Amazon Bedrock provides managed access to foundation models through APIs. Applications can invoke supported models without operating the model's underlying accelerator cluster.

Common integration responsibilities include:

- IAM permissions for model invocation.
- Region and inference-profile selection.
- Request and response handling.
- Usage and cost monitoring.
- Application-level logging and tracing.
- Guardrails and other supported safety controls.
- Data handling and retention review.

### Invoking Ergo Through Bedrock

The notebook provides a Python example using the AWS SDK (`boto3`) and the Bedrock `converse` API. It identifies the model ID `amazon.ergo-1.0`, the US geographic inference profile `us.amazon.ergo-1.0`, and the global profile `global.amazon.ergo-1.0`.

The example requires AWS credentials, permissions, and access to the model in a supported configuration. It is not a no-account local lab. Do not run it unless the required AWS access and cost approval are available.

### Amazon Bedrock Data Handling

The notebook discusses the service-specific Zero Data Retention (ZDR) and Zero Operator Access (ZOA) statements for Ergo on Bedrock. These should be reviewed alongside the applicable AWS service terms, region configuration, and organizational policies.

A provider's data-handling policy does not automatically govern data retained by the customer's own applications, logs, traces, or connected downstream systems.

### Amazon SageMaker AI

SageMaker AI provides capabilities for building, customizing, and deploying models. Its hosting options include real-time inference endpoints and inference components.

Typical deployment inputs include:

- Model artifacts in Amazon S3.
- An execution IAM role.
- A supported inference container image.
- An instance type and count.
- VPC and network configuration.
- Encryption and access controls.
- Startup and model-download timeouts.

### Bedrock vs SageMaker AI

| Area | Amazon Bedrock | Amazon SageMaker AI |
|---|---|---|
| Primary role | Managed access to foundation models | Model development, customization, and deployment |
| Infrastructure management | Highly abstracted for model inference | More deployment and compute configuration |
| Model selection | Supported provider and imported models | Broad model and custom artifact workflows |
| Serving interface | Managed runtime APIs | Managed endpoints and inference components |
| Infrastructure control | Service-defined | More control over instance and endpoint configuration |
| Typical use | Integrating foundation models into applications | Custom model workflows and tailored hosting |

These services can be used together in a broader enterprise AI platform.

## 6. Enterprise Deployment Architecture

A production architecture separates application responsibilities from model-specific inference details.

### Reference Architecture

```text
Application Users
       |
API Gateway / Application Entry
       |
Authentication and Authorization
       |
Model Application
       |
Model Abstraction / Adapter
       |
Model Serving Endpoint
   /               \
Managed Inference  Self-Hosted
Amazon Bedrock     vLLM / SGLang
   \               /
       Model Runtime
            |
     Logs / Metrics / Traces
            |
     Evaluation and Governance
            |
     Release and Model Registry
```

The model abstraction layer separates application logic from the provider-specific inference interface. This can make it easier to change models or deployment targets without rewriting the entire application.

### Core Architecture Components

| Component | Responsibility |
|---|---|
| API Gateway | Entry point, routing, quotas, and request controls |
| Identity provider | Authentication and identity management |
| Authorization layer | Determines what users and services may access |
| Application service | Implements business logic and request orchestration |
| Model adapter | Connects to the selected model provider or runtime |
| Model endpoint | Executes model inference |
| Secrets manager | Stores credentials and sensitive configuration |
| Observability platform | Collects logs, metrics, and traces |
| Evaluation service | Measures output quality and regression |
| Model registry | Tracks approved model versions and lifecycle state |

The unit also reviews network and security boundaries, including public entry points, private services, model endpoint access, egress, data stores, artifact repositories, administrative paths, and audit destinations.

## 7. Cloud Deployment Lifecycle

A production deployment is not a one-time action. It is a managed lifecycle with defined owners, quality gates, and operational controls.

```text
Model Selection
      |
Model and License Review
      |
Infrastructure Assessment
      |
Evaluation and Approval
      |
Deployment Packaging
      |
Staging Deployment
      |
Production Release
      |
Monitoring and Evaluation
      |
Update / Rollback / Retire
```

### Lifecycle Stages

1. **Model Selection** — assess business task, output quality, modalities, context and output limits, latency, throughput, license, hosting options, hardware, and governance requirements.
2. **Model and License Review** — review the model card, intended use, license, acceptable use policy, version, limitations, evaluation evidence, safety documentation, and redistribution conditions.
3. **Infrastructure Assessment** — translate model and workload requirements into accelerator, storage, network, capacity, and availability requirements.
4. **Evaluation and Approval** — assess correctness, instruction following, safety, robustness, latency, throughput, cost, stability, and regression.
5. **Packaging and Release Preparation** — record model identifier, application revision, container image, dependencies, configuration, prompts, tools, evaluation results, and rollback instructions.
6. **Staging Deployment** — validate startup, readiness, endpoint connectivity, access control, schemas, timeout and retry behaviour, observability, performance, and recovery.
7. **Production Release** — establish an approved release owner, release process, health checks, monitoring, rollback criteria, incident ownership, and cost limits.

A release should be traceable to the evaluation and approval records.

## 8. Model Release and Version Management

### Why Model Versioning Matters

Model behaviour can change when any of the following changes:

- Model weights or provider model version.
- Quantization or runtime implementation.
- Prompt templates and system instructions.
- Tool definitions.
- Retrieval data or embedding model.
- Generation parameters.
- Application code.

A model name alone may not fully identify the behaviour of a deployed AI application.

### Version the Full AI Application

A release record should include the relevant versions of:

| Artifact | Example identifier |
|---|---|
| Model | `amazon.ergo-1.0` |
| Application | `customer-assistant:2.4.0` |
| Container image | `sha256:...` |
| Prompt template | `support-prompt:1.7` |
| Tool schema | `tools:1.2` |
| Evaluation suite | `support-eval:2026-12` |
| Configuration | `production-config:14` |

These are illustrative identifiers. The principle is to version the complete system configuration, not just the model.

### Model Registry and Release States

A registry provides a controlled record of model versions and their lifecycle status.

```text
Development
    |
Evaluation
    |
Approved
    |
Staging
    |
Production
    |
Archived
```

The notebook identifies MLflow Model Registry as one option for managing model versions and aliases in supported workflows. For LLM applications, prompt versions, provider model identifiers, and application releases should also be tracked.

### Deployment Strategies

| Strategy | Description | Main benefit |
|---|---|---|
| Blue-green | Maintain two environments and switch traffic | Fast cutover and rollback |
| Canary | Send a small portion of traffic to the new release | Limits initial exposure |
| Rolling update | Replace instances gradually | Reduces simultaneous replacement |
| Shadow deployment | Send copied traffic to a new version without using its response for users | Allows comparison before release |

### Rollback

Rollback returns the service to a previously approved release when a new version fails acceptance criteria or causes production problems.

A reliable rollback requires preserving the previous image or artifact, model identifier or endpoint, compatible configuration, prompt and tool versions, dependencies, and release records. Rollback should be tested as part of release readiness.

## 9. Scaling, Reliability, and Cost Management

### Scaling Dimensions

LLM services have several scaling dimensions:

- Concurrent requests.
- Input tokens per second.
- Output tokens per second.
- Context length.
- Model replicas or inference workers.
- Accelerator memory and compute.
- Queue depth and waiting time.

Request count alone is not sufficient to estimate LLM capacity because requests can differ significantly in token length and compute demand.

### Scaling Approaches

| Approach | Purpose |
|---|---|
| Horizontal scaling | Add serving replicas or workers |
| Vertical scaling | Increase resources per instance |
| Dynamic batching | Process multiple requests together |
| Request queueing | Control bursts and protect runtime capacity |
| Autoscaling | Adjust capacity based on demand signals |
| Model routing | Direct requests to suitable models or capacity pools |
| Caching | Reuse eligible results or intermediate computation |

Scaling must be tested with representative workloads. More replicas do not always produce linear throughput improvements, particularly when accelerator memory or interconnect bandwidth is constrained.

### Reliability and Service-Level Objectives

The notebook distinguishes:

- **SLO (Service-Level Objective):** a target for service reliability or performance over a period.
- **SLA (Service-Level Agreement):** a formal commitment, often contractual.
- **Error budget:** the amount of unreliability allowed by an SLO over its measurement window.

Example SLO dimensions include availability, P95 or P99 latency, error rate, time to first token, and successful request completion rate.

### Cost Model

A cloud model-serving cost assessment should include:

- Input and output token charges.
- Provisioned inference capacity.
- Accelerator instance hours.
- Storage for weights and artifacts.
- Network transfer.
- Logging and trace storage.
- Evaluation and batch processing.
- High availability and redundancy.
- Engineering and operational effort.

For agentic workloads, the notebook introduces cost per successful task:

\[
\text{Cost per successful task} =
\frac{\text{Total operating cost}}{\text{Number of successfully completed tasks}}
\]

This accounts for workflows that may involve multiple model calls, tool calls, retries, and validation steps.

## 10. Security, Privacy, and Governance

### Shared Responsibility

Cloud providers secure underlying services and infrastructure according to their service model. Customers remain responsible for their applications, identities, permissions, data classification, configurations, and usage.

The exact boundary varies by service and should be documented for each deployment.

### Identity and Access Management

Apply least privilege to:

- Application identities.
- Model invocation permissions.
- Deployment roles.
- Model artifact access.
- Monitoring and logging access.
- Administrative operations.

Use workload identities or managed roles where available. Avoid embedding long-lived credentials in source code, container images, notebooks, or committed environment files.

### Data Protection

Review the full data path:

```text
User Input
    |
Application Logs
    |
Prompt Processing
    |
Model Provider / Runtime
    |
Generated Output
    |
Trace and Evaluation Storage
```

Sensitive data may be present at multiple points. Define what is collected, where it is stored, who can access it, how long it is retained, and how it is deleted.

### Governance Controls

A governance process should define:

- Approved model sources and versions.
- License and acceptable-use review.
- Data classification and permitted use.
- Evaluation and approval requirements.
- Human oversight for high-impact workflows.
- Audit records and release ownership.
- Incident reporting and response.
- Periodic reassessment of model risk.

Open weights provide technical flexibility, but do not remove legal, security, privacy, or governance obligations.

## 11. Production Monitoring and Continuous Improvement

### Operational Monitoring

Monitor the application and model runtime together.

| Area | Signals |
|---|---|
| Availability | Health, readiness, failed requests |
| Performance | Latency, TTFT, tokens per second |
| Capacity | Queue depth, concurrency, accelerator utilization |
| Cost | Token usage, compute hours, cost per task |
| Reliability | Timeouts, retries, error rate |
| Model behaviour | Output quality, refusal rate, evaluation results |
| Security | Access failures, unusual usage, policy violations |

Operational metrics should be linked to model, application, and configuration versions.

### Continuous Evaluation

A model may remain operationally healthy while output quality changes because of prompt edits, retrieval changes, new user behaviour, or model updates.

A continuous evaluation process can include:

1. A stable evaluation dataset.
2. Task-specific quality criteria.
3. Automated checks where suitable.
4. Human review for ambiguous or high-impact outputs.
5. Regression comparisons against the approved release.
6. A documented approval decision.

Evaluation datasets should be representative of real usage while respecting privacy and data governance requirements.

### Continuous Training and Updating

Continuous Training (CT) refers to automatically or regularly retraining models when new data or conditions justify it.

For foundation models, organizations more commonly update prompts, retrieval sources, adapters, fine-tuned variants, or provider model versions rather than retrain the full foundation model.

Updates should be driven by evidence, evaluation results, business need, and risk review. Automatic deployment of every new model version is not a safe default.

### Incident Management

Potential incidents include endpoint unavailability, latency or throughput degradation, increased error rates, abnormal usage or cost spikes, security or privacy events, quality regression, and provider model deprecation.

A response process should identify the incident owner, affected release, customer impact, mitigation, rollback option, and post-incident actions.

## 12. Model Retirement and Lifecycle Review

A model or deployment may be retired because:

- A newer approved version replaces it.
- The provider announces a lifecycle change.
- Quality no longer meets business requirements.
- Cost or performance is no longer acceptable.
- A license or compliance requirement changes.
- Security or safety risks cannot be adequately mitigated.
- The business use case is discontinued.

### Retirement Checklist

- Identify all applications using the model.
- Notify affected stakeholders.
- Select and evaluate a replacement where needed.
- Migrate traffic and validate the replacement.
- Preserve required model and release records.
- Export or retain necessary audit evidence.
- Remove obsolete credentials and permissions.
- Delete endpoints and unused infrastructure.
- Apply data-retention and deletion policies.
- Update architecture and operational documentation.

Retirement is a managed lifecycle stage, not simply deleting an endpoint.

## 13. Review and Further Reading

### Key Concepts

| Concept | Description |
|---|---|
| Open weights | Trained model weights are available under stated terms |
| Managed inference | Provider operates the model-serving infrastructure |
| Self-hosting | Organization operates the model runtime and infrastructure |
| Mixture of Experts | Architecture that routes tokens through selected expert components |
| Total parameters | Total parameter count in the model |
| Active parameters | Parameters used for a token's computation |
| Context window | Maximum token context supported by the model specification |
| Quantization | Lower-precision representation of model weights or computation |
| Model endpoint | Interface used by applications to request inference |
| Model registry | System for tracking model versions and lifecycle status |
| Canary release | Gradual release to a small portion of traffic |
| Rollback | Return to a previously approved release |
| SLO | Defined target for service reliability or performance |
| Continuous evaluation | Repeated assessment of model behaviour and quality |

### Architecture Decision Questions

When reviewing an enterprise model deployment, ask:

1. What business task must the model perform?
2. Which model version and license are approved?
3. What are the workload's latency, throughput, and context requirements?
4. Is managed inference or self-hosting the better fit?
5. What compute, storage, and network capacity is required?
6. How will identity, data protection, and access control be implemented?
7. How will the release be evaluated and approved?
8. How will the service be monitored?
9. What is the rollback strategy?
10. How will the model be updated or retired?

---

## Recommended Study Approach

1. Start with the enterprise deployment diagram and identify the components that do not exist in a simple local application.
2. Review the Ergo model profile and distinguish total parameters, active parameters, and context length.
3. Work through the memory estimates and discuss why they are not complete hardware specifications.
4. Compare managed inference and self-hosting using the decision matrix.
5. Study the roles of Bedrock and SageMaker AI and identify which operational responsibilities each service abstracts.
6. Trace the cloud deployment lifecycle from model selection through production release.
7. Compare versioning, deployment strategies, and rollback requirements.
8. Review scaling dimensions, SLOs, and cost per successful task.
9. Examine the security, privacy, governance, and data-retention considerations.
10. Finish with the architecture decision questions and model retirement checklist.

## Completion Checklist

- [ ] I can interpret the deployment-relevant fields in a model card.
- [ ] I can explain open weights and how they differ from managed model access.
- [ ] I understand the difference between total and active parameters in an MoE model.
- [ ] I can explain how context length affects inference memory.
- [ ] I can make a first-order model weight storage estimate.
- [ ] I understand why real hardware planning requires more than parameter count.
- [ ] I can compare managed inference and self-hosting.
- [ ] I can explain the different roles of Amazon Bedrock and SageMaker AI.
- [ ] I can identify the components of an enterprise model-serving architecture.
- [ ] I understand the stages of a cloud deployment lifecycle.
- [ ] I can describe how to version the full AI application.
- [ ] I can compare blue-green, canary, rolling, and shadow deployment.
- [ ] I understand rollback requirements.
- [ ] I can identify LLM scaling dimensions and cost drivers.
- [ ] I can distinguish SLOs, SLAs, and error budgets.
- [ ] I understand shared responsibility, least privilege, and data protection.
- [ ] I can describe continuous evaluation and incident management.
- [ ] I can prepare a model retirement checklist.

## Important Scope Notes

- This notebook is an **architecture and lifecycle study unit**. It contains conceptual explanations, comparison tables, diagrams, decision frameworks, and a Python example for invoking Ergo through Amazon Bedrock.
- The notebook does not deploy Ergo, provision SageMaker endpoints, configure a vLLM or SGLang cluster, or execute a production cloud release.
- The Bedrock invocation example requires AWS credentials, model access, supported region/profile configuration, and approval for any associated charges.
- The weight-storage figures are simplified arithmetic estimates, not verified checkpoint sizes or complete hardware recommendations.
- Model specifications, model availability, regional support, service features, pricing, and license terms can change. Verify current official documentation before making deployment decisions.
- The notebook discusses MLflow tracking and tracing as part of enterprise operations, but does not include a hands-on MLflow tracking or tracing implementation in this unit.
- No Colab URL was supplied with this notebook, so this README does not include an Open in Colab badge.

## Technical References

- [Amazon Ergo announcement](https://www.aboutamazon.com/amazon-ergo)
- [Amazon Ergo product page](https://aws.amazon.com/products/ergo/)
- [Amazon Ergo model card](https://docs.aws.amazon.com/bedrock/latest/userguide/model-card-amazon-ergo-1-0.html)
- [Amazon Ergo license FAQ](https://docs.aws.amazon.com/en_en/bedrock/latest/userguide/model-card-amazon-ergo-1-0-license.html)
- [Amazon Ergo on Hugging Face](https://huggingface.co/Amazon-FMR/Ergo)
- [Amazon Bedrock inference](https://docs.aws.amazon.com/bedrock/latest/userguide/inference.html)
- [SageMaker AI real-time endpoints](https://docs.aws.amazon.com/sagemaker/latest/dg/realtime-endpoints-deploy-models.html)
- [vLLM Documentation](https://docs.vllm.ai/)
- [SGLang Documentation](https://docs.sglang.ai/)
- [MLflow Documentation](https://mlflow.org/docs/latest/)
