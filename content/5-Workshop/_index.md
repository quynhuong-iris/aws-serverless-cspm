---
title: "Workshop"
date: 2026-11-30
weight: 5
chapter: false
pre: " <b> 5. </b> "
---

# Event-Driven Serverless CSPM on AWS

#### Overview

**Event-Driven Serverless CSPM (Cloud Security Posture Management)** provides automated configuration auditing and real-time misconfiguration detection on AWS without relying on always-on servers.

In this lab, you will build, configure, and test an end-to-end compliance monitoring pipeline using native AWS Serverless services (`AWS Config`, `AWS Lambda`, `Amazon EventBridge`, and `Amazon SNS`) to safeguard four core infrastructure resource types (**Amazon S3**, **Amazon EC2**, **Security Groups**, and **Amazon RDS**) and deliver actionable violation alerts to Gmail within roughly 30–90 seconds of a configuration change.

The architecture pairs two primary evaluation and event-routing layers to maintain accuracy and keep operating costs low:
+ **AWS Config & Lambda Rule Evaluator** - Selectively records resource configuration changes, archives history snapshots in Amazon S3, and evaluates 9 compliance rules (combining AWS Managed Rules and 4 Custom Python Rules with unified `Exempt=true` tag-based bypass support).
+ **Amazon EventBridge & Lambda Alert Formatter** - Filters strictly for `NON_COMPLIANT` state transitions to suppress `COMPLIANT` noise, formats human-readable security alerts, and dispatches them via Amazon SNS to the Security Admin's inbox.

#### Content

1. [Workshop Overview & Estimated Cost](5.1-Workshop-overview/)
2. [Provision Base Infrastructure (S3, SNS & IAM)](5.2-Prerequisite/)
3. [Configure AWS Config & Managed Rules](5.3-Config-and-Managed-Rules/)
4. [Deploy Rule Evaluator Functions and Alerting Pipeline](5.4-Lambda-and-Alerting/)
5. [Provision Test Resources and End-to-End Validation](5.5-Testing-and-Validation/)
6. [Resource Cleanup](5.6-Cleanup/)