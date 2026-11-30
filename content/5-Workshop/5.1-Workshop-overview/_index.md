---
title : "Workshop Overview"
date : 2026-11-30
weight : 1
chapter : false
pre : " <b> 5.1. </b> "
---

#### Introduction to Event-Driven Serverless CSPM

+ **Event-Driven Serverless CSPM (Cloud Security Posture Management)** is an architecture that automates configuration auditing and real-time misconfiguration detection on AWS. It reacts immediately to infrastructure changes without requiring always-on scanning servers.
+ The solution combines **AWS Config** with serverless **AWS Lambda** functions and **Amazon EventBridge** to detect four common misconfiguration risks across **Amazon S3**, **Amazon EC2**, **Security Groups**, and **Amazon RDS**, delivering actionable email alerts to the Security Admin within approximately 30–90 seconds.

#### Workshop Overview

In this lab, you will deploy a five-layer serverless architecture operating end-to-end in the `us-east-1` region:

+ **Recording & Compliance Evaluation Layer** uses **AWS Config** to selectively track critical resource types, archive configuration history snapshots in **Amazon S3**, and invoke a custom Python **Rule Evaluator** Lambda function (checking required EC2 tags, open Security Group ports, public S3 buckets, and publicly accessible RDS instances, with unified `Exempt=true` tag-based bypass support).
+ **Event Routing & Real-Time Alerting Layer** uses **Amazon EventBridge** to filter strictly for `NON_COMPLIANT` state transitions, pass violation details to an **Alert Formatter** Lambda function, and publish human-readable notifications through **Amazon SNS** to Gmail. The entire workflow is backed by centralized execution logging, least-privilege IAM roles, and automated budget alerts.

![Architecture Overview](https://github.com/quynhuong-iris/aws-serverless-cspm/blob/main/static/images/5-Workshop/5.1-Workshop-overview/cspm-architecture.jpg)
