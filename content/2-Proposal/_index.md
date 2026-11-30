---
title: "Proposal"
date: 2026-09-14
weight: 2
chapter: false
pre: " <b> 2. </b> "
---

# Event-Driven Serverless CSPM on AWS
### A Cost-Optimized, Real-Time Cloud Security Posture Management Solution

---

### 1. Executive Summary

The **Event-Driven Serverless CSPM (Cloud Security Posture Management)** platform is designed to automate configuration auditing and real-time misconfiguration detection across AWS environments. The solution focuses on safeguarding four critical infrastructure resource types—**Amazon S3**, **Amazon EC2**, **Security Groups**, and **Amazon RDS**—while remaining extensible to multi-account setups via AWS Config Aggregator. Built on native AWS Serverless services (`AWS Config`, `Amazon EventBridge`, `AWS Lambda`, and `Amazon SNS`), the system reduces the operational overhead of always-on servers and expensive third-party licensing, delivering actionable compliance violation alerts to the Security Admin's Gmail inbox within approximately 30–90 seconds of a configuration change.

---

### 2. Problem Statement

#### Current Problem
- **Detection Latency in Manual Audits:** Manual security reviews or hourly cron-based scripts leave an exposure window between the moment an engineer modifies cloud infrastructure and when security teams detect misconfigurations (such as opening SSH port `22` to `0.0.0.0/0` or disabling S3 Block Public Access).
- **High Commercial Tooling Costs:** Enterprise CSPM platforms carry substantial licensing fees that exceed the budgets of small engineering teams, startups, and academic or internship environments.
- **Alert Fatigue:** Naive monitoring setups often forward non-actionable `COMPLIANT` events or raw, deeply nested JSON payloads, causing operators to overlook critical security findings.

#### Solution
The platform leverages **AWS Config** for selective configuration recording and auditing (9 active rules combining AWS Managed Rules and Custom Rules), paired with **AWS Lambda (`Rule Evaluator`)** to evaluate compliance across four custom Python rules (`check-ec2-tags`, `check-sg-ports`, `check-s3-public`, `check-rds-public`) featuring a unified tag-based exemption mechanism (`Exempt=true`). Whenever a resource transitions into violation, **Amazon EventBridge** filters strictly for `NON_COMPLIANT` events and invokes **AWS Lambda (`Alert Formatter`)** to compose a clear, structured alert published via **Amazon SNS (`cspm-security-alerts`)** to Gmail. Execution logs are centralized in **Amazon CloudWatch Logs**, access is governed by least-privilege **AWS IAM** roles, and spending is tracked via **AWS Budgets**.

#### Benefits and Return on Investment (ROI)
- **Operational & Security Value:** Reduces mean time to detect (MTTD) configuration drift from hours or days to under two minutes, providing resource identifiers and violation details directly inside alert emails.
- **Cost Efficiency:** Estimated operating cost is approximately **$1.42/month** (**~$17.04/year**) during Year 1 with Free Tier benefits, and roughly **$1.60/month** (**~$19.20/year**) from Year 2 onward. Even when scaling up monitored workloads (for example, adding 100 EC2 instances adds only around **$0.30/month** in AWS Config charges), the architecture remains highly economical compared to commercial platforms while saving manual audit effort.

---

### 3. Solution Architecture

![Event-Driven Serverless CSPM Architecture on AWS](![Event-Driven Serverless CSPM Architecture on AWS](https://quynhuong-iris.github.io/aws-serverless-cspm/images/2-Proposal/cspm-architecture.jpg))

The platform implements a **5-layer event-driven serverless architecture** (`AWS Cloud`, `Region us-east-1`, `Monitoring & Logging`, `Security & Identity`, and `FinOps & Cost`) operating across a **9-step end-to-end flow**:

#### AWS Services Used
- **AWS Config (Regional):** Records configuration changes selectively, running 9 rules (AWS Managed Rules and 4 Custom Lambda Rules) across target resource types.
- **Amazon S3 — `S3 Config Bucket` (Regional):** Asynchronously stores configuration history snapshots (`Config History`) for long-term auditing and forensic traceability.
- **AWS Lambda (Regional — 2 functions):**
  - `Lambda: Rule Evaluator` (`CSPM-CONFIG-RULE-EVALUATOR`): Parses `ConfigurationItem` payloads, enforces `Exempt=true` tag bypasses, and reports compliance states via `config:PutEvaluations`.
  - `Lambda: Alert Formatter`: Extracts violation metadata from EventBridge events, formats human-readable alerts, and publishes them via `sns:Publish`.
- **Amazon EventBridge (Regional):** Captures `Compliance Change Events` emitted by AWS Config and filters exclusively for `NON_COMPLIANT` transitions.
- **Amazon SNS — `cspm-security-alerts` (Regional):** Delivers email notifications to the `Security Admin (Gmail)`.
- **Amazon CloudWatch Logs (Regional):** Collects asynchronous `Execution Logs` from both Lambda functions for operational monitoring and troubleshooting.
- **AWS IAM (Global):** Enforces Least Privilege by isolating execution roles per Lambda function and AWS Config service principal.
- **AWS Budgets (Global):** Monitors account-wide `Cost & Usage Data` and triggers early alerts if spending approaches configured thresholds.

#### Component Design
- **Detection & Audit Layer:** When a `DevOps / Cloud Engineer` creates or modifies resources, AWS Config records the new state, delivers history snapshots to `S3 Config Bucket`, and initiates compliance evaluation.
- **Custom Evaluation Layer:** `Lambda: Rule Evaluator` dispatches incoming items to four modular rule files inside `rules/` (`check_ec2_required_tags.py`, `check_sg_open_ports.py`, `check_s3_public.py`, `check_rds_public.py`) and returns evaluations to AWS Config.
- **Routing & Notification Layer:** EventBridge suppresses `COMPLIANT` noise and forwards violations to `Lambda: Alert Formatter` for SNS email delivery.
- **Governance & Observability Layer:** CloudWatch Logs, IAM, and Budgets wrap the entire lifecycle to ensure auditability, strict access boundaries, and budget control.

---

### 4. Technical Implementation

#### Implementation Phases
1. **Foundational Study & Architecture Design (Weeks 1–7):** Master core AWS services (EC2, IAM, VPC, S3, RDS, Config, EventBridge, Lambda, SNS), design the 5-layer architecture blueprint, and scaffold the modular codebase.
2. **Cost Modeling & Recording Scope Optimization (Weeks 2 & 5):** Configure AWS Budgets and scope the AWS Config Recorder exclusively to high-priority resource types to keep recorded Configuration Item (CI) counts predictable.
3. **Code Development & IAM Hardening (Weeks 7–9):** Implement four custom Python (`boto3`) rules with `Exempt=true` tag bypasses, build `Alert Formatter`, and isolate least-privilege IAM Execution Roles.
4. **Live QA Testing & Documentation Packaging (Weeks 10–12):** Execute structured test cases (`TC-EC2`, `TC-SG`, `TC-S3`, `TC-RDS`), record live demo scenarios, finalize bilingual Hugo documentation, and clean up lab resources.

#### Technical Requirements
- **Deployment Environment:** An AWS account operating in `us-east-1`, configured with AWS CLI v2 and Python 3.12+ (`boto3`).
- **Codebase Structure:** Modular Python layout (`lambda_function.py` dispatching to the `rules/` package) enabling new compliance checks to be added without altering core orchestration logic.
- **Operational Security:** No hardcoded credentials or sensitive ARNs in source code (managed via Lambda environment variables and IAM Roles), with real AWS Account IDs redacted from public diagrams and documentation.

---

### 5. Timeline & Milestones

- **Month 1 (Weeks 1–4 | 14/09/2026 – 09/10/2026):** Onboard with FCAJ, configure AWS CLI, harden IAM & AWS Budgets, and practice VPC networking, Security Groups, and S3/RDS security controls.
- **Month 2 (Weeks 5–8 | 12/10/2026 – 06/11/2026):** Deploy AWS Config Recorder, build the EventBridge → Lambda → SNS → Gmail notification pipeline, finalize the 5-layer architecture, and implement the first two custom rules (`EC2 Tags`, `SG Open Ports`).
- **Month 3 (Weeks 9–12 | 09/11/2026 – 14/12/2026):** Complete the remaining custom rules (`S3 Public`, `RDS Public`) and `Alert Formatter`, execute end-to-end QA testing, tighten IAM roles, record the live demo video, and submit final deliverables before **14/12/2026**.

---

### 6. Budget Estimation

Infrastructure costs are modeled based on estimated monthly usage (9 Config rules, ~500 CIs/month, two 128 MB Lambda functions) alongside AWS Free Tier allowances:

#### Service-by-Service Breakdown
- **AWS Config (Regional):** `~$1.40/month` | `~$16.80/year` — Modeled at `9 rules × 500 CIs = 4,500 evaluations/month` (first 1,000 CIs/month free during the first 12 months).
- **AWS Lambda (Regional):** `$0.00/month` | `$0.00/year` — Modeled at `2 functions × 10,000 invocations` (`128 MB × 3s`), covered under the Always Free Tier (`1M requests + 400,000 GB-s/month`).
- **Amazon EventBridge (Regional):** `$0.00/month` | `$0.00/year` — Modeled at `~10,000 custom events/month`, covered under the Always Free Tier (`1M events/month`).
- **Amazon SNS (Regional):** `$0.00/month` | `$0.00/year` — Modeled at `~500 email notifications/month`, covered under the Always Free Tier (`1,000 emails/month`).
- **Amazon S3 (Regional):** `~$0.02/month` | `~$0.24/year` — Modeled at `~1 GB storage + 10,000 PUT/GET requests` (first 12 months include `5 GB + 20,000 GET + 2,000 PUT` free).
- **Amazon CloudWatch Logs (Regional):** `~$0.00/month` (Year 1) | `~$1.50/year` (Year 2+) — Modeled at `~5 GB ingestion + 5 GB storage/month` (covered during Year 1 by the `5 GB ingestion + 5 GB storage` allowance).
- **AWS IAM (Global):** `$0.00/month` | `$0.00/year` — Execution Roles and Resource Policies are provided at no charge.
- **AWS Budgets (Global):** `$0.00/month` | `$0.00/year` — Uses `1 budget alert`, covered under the Always Free Tier (`2 budgets/month`).

#### Cost Summary by Scenario
- **Year 1 (with Free Tier):** **`~$1.42/month`** (**`~$17.04/year`**) — AWS Config accounts for the primary spend.
- **Year 2+ (post-Free Tier for S3 & CloudWatch Logs):** **`~$1.60/month`** (**`~$19.20/year`**) — Slight increase from S3 storage and CloudWatch Logs ingestion/retention.
- **Scaled Scenario (`×5` resources):** **`~$5.00 – $8.00/month`** (**`~$60 – $96/year`**) — AWS Config scales linearly with recorded CIs.

#### Marginal Cost When Scaling EC2 Instances
- **+1 EC2 instance:** adds `~1 Config CI/month` → **`+$0.003/month`**.
- **+10 EC2 instances:** **`+$0.03/month`**.
- **+100 EC2 instances:** **`+$0.30/month`**.

---

### 7. Risk Assessment

#### Risk Matrix
- **Unexpected AWS Config cost spikes caused by rapid configuration loops:** Medium impact, low likelihood.
- **Alert fatigue or duplicate email notifications during repeated edits:** Medium impact, medium likelihood.
- **IAM permission gaps blocking `config:PutEvaluations` or `sns:Publish`:** High impact, low likelihood.

#### Mitigation Strategy
- **Cost Governance:** Restrict the AWS Config Recorder to critical resource types rather than recording all resources, backed by automated **AWS Budgets** threshold alerts.
- **Noise Suppression:** Enforce `Filter: NON_COMPLIANT` directly at the **Amazon EventBridge** rule layer and support `Exempt=true` resource tags for approved test exceptions.
- **Access & Observability:** Validate IAM policies with IAM Policy Simulator prior to deployment and stream detailed execution traces to **Amazon CloudWatch Logs**.

#### Contingency Plan
- Pause the AWS Config Recorder via AWS CLI (`aws configservice stop-configuration-recorder`) immediately if AWS Budgets triggers an unexpected cost threshold alert.
- Maintain all Python rule modules, EventBridge patterns, and IAM policy templates in GitHub for rapid redeployment across regions or accounts.

---

### 8. Expected Outcomes

- **Technical Improvements:** Deliver a lightweight serverless CSPM capable of detecting and alerting on four high-impact AWS misconfiguration categories (`EC2 Tags`, `Security Group Open Ports`, `S3 Public Access`, `RDS Public Access`) in under two minutes.
- **Long-Term Value:** Provide a modular foundation that can be extended with additional custom checks under `rules/`, automated remediation workflows via AWS Systems Manager Automation, or multi-account visibility through AWS Config Aggregator.
