---
title: "Building a Serverless CSPM on AWS with Real-Time Slack Alerts"
date: 2026-11-30
weight: 2
chapter: false
pre: " <b> 3.2. </b> "
---

# BUILDING A SERVERLESS CSPM ON AWS WITH REAL-TIME SLACK ALERTS

Accidentally leaving SSH port `22` open to `0.0.0.0/0` after quick debugging or disabling S3 Block Public Access can expose cloud resources to automated scanners within minutes. Rather than paying high licensing fees for commercial CSPM tools or enabling full-scale AWS Config and Security Hub for small teams, you can build an event-driven serverless CSPM using native AWS services that detects misconfigurations and alerts Slack within 5–15 seconds at minimal operating cost.

### Key Takeaways:

- **Event-Driven Pipeline:** `[AWS Action]` ➔ `[CloudTrail]` (records API call) ➔ `[EventBridge]` (matches risky events) ➔ `[AWS Lambda]` (inspects payload) ➔ `[Slack]` (delivers immediate alert).
- **Targeted EventBridge Filtering:** Use a Custom Event Pattern tracking Security Group ingress changes (`AuthorizeSecurityGroupIngress`, `ModifySecurityGroupRules`) to eliminate noise and avoid unnecessary Lambda invocations.
- **Payload Inspection & Attribution via Lambda (Python):** Parse CloudTrail JSON events to check whether `0.0.0.0/0` or `::/0` is exposed on sensitive ports (`22`, `3389`, or `-1` for all ports), while extracting the actor's IAM User/Role ARN to mention them directly in Slack.
- **Extensible Across Core AWS Services:** Expand Event Patterns to monitor S3 (`PutBucketPublicAccessBlock`, `PutBucketPolicy`), IAM (`CreateUser`, `AttachUserPolicy`), RDS (`ModifyDBInstance`), and CloudTrail (`StopLogging` to catch log-tampering attempts).

**Practical Lesson Learned:** Although Lambda can call AWS APIs to automatically revert non-compliant rules (Auto-remediation), run the system in alert-only mode for the first 2–3 weeks to tune out false positives. Afterward, restrict automated remediation strictly to resources tagged with `Environment=Production` so sandbox testing by developers is not disrupted.

---

### Architecture & Screenshots

![Event-driven Serverless CSPM to Slack workflow](cspm-slack-architecture.png)
*(Replace `cspm-slack-architecture.png` with your actual architecture diagram or Slack alert screenshot filename)*

---

### Post Link

- **Post Link:** [View Original Post on Facebook](---
title: "Building a Serverless CSPM on AWS with Real-Time Slack Alerts"
date: 2026-11-30
weight: 2
chapter: false
pre: " <b> 3.2. </b> "
---

# BUILDING A SERVERLESS CSPM ON AWS WITH REAL-TIME SLACK ALERTS

Accidentally leaving SSH port `22` open to `0.0.0.0/0` after quick debugging or disabling S3 Block Public Access can expose cloud resources to automated scanners within minutes. Rather than paying high licensing fees for commercial CSPM tools or enabling full-scale AWS Config and Security Hub for small teams, you can build an event-driven serverless CSPM using native AWS services that detects misconfigurations and alerts Slack within 5–15 seconds at minimal operating cost.

### Key Takeaways:

- **Event-Driven Pipeline:** `[AWS Action]` ➔ `[CloudTrail]` (records API call) ➔ `[EventBridge]` (matches risky events) ➔ `[AWS Lambda]` (inspects payload) ➔ `[Slack]` (delivers immediate alert).
- **Targeted EventBridge Filtering:** Use a Custom Event Pattern tracking Security Group ingress changes (`AuthorizeSecurityGroupIngress`, `ModifySecurityGroupRules`) to eliminate noise and avoid unnecessary Lambda invocations.
- **Payload Inspection & Attribution via Lambda (Python):** Parse CloudTrail JSON events to check whether `0.0.0.0/0` or `::/0` is exposed on sensitive ports (`22`, `3389`, or `-1` for all ports), while extracting the actor's IAM User/Role ARN to mention them directly in Slack.
- **Extensible Across Core AWS Services:** Expand Event Patterns to monitor S3 (`PutBucketPublicAccessBlock`, `PutBucketPolicy`), IAM (`CreateUser`, `AttachUserPolicy`), RDS (`ModifyDBInstance`), and CloudTrail (`StopLogging` to catch log-tampering attempts).

**Practical Lesson Learned:** Although Lambda can call AWS APIs to automatically revert non-compliant rules (Auto-remediation), run the system in alert-only mode for the first 2–3 weeks to tune out false positives. Afterward, restrict automated remediation strictly to resources tagged with `Environment=Production` so sandbox testing by developers is not disrupted.

---

### Architecture & Screenshots

![Event-driven Serverless CSPM to Slack workflow](Blog_2.png)

---

### Post Link

- **Post Link:** [View Original Post on Facebook](https://www.facebook.com/your-post-link)

---

### Implementation Guide

- **Quick Setup Summary:**
  1. **Enable AWS CloudTrail:** Ensure at least one active Trail is recording **Management Events** (`Write` mode).
  2. **Create an Amazon EventBridge Rule:** Configure a Custom Event Pattern matching `source: ["aws.ec2"]` for `AuthorizeSecurityGroupIngress` and `ModifySecurityGroupRules`.
  3. **Deploy AWS Lambda & Connect Slack:** Implement a Python Lambda target that checks for `0.0.0.0/0` or `::/0` exposure on sensitive ports (`22`, `3389`, `-1`), extracts the actor's IAM ARN, and posts alerts via a Slack Webhook.)

---

### Implementation Guide

- **Quick Setup Summary:**
  1. **Enable AWS CloudTrail:** Ensure at least one active Trail is recording **Management Events** (`Write` mode).
  2. **Create an Amazon EventBridge Rule:** Configure a Custom Event Pattern matching `source: ["aws.ec2"]` for `AuthorizeSecurityGroupIngress` and `ModifySecurityGroupRules`.
  3. **Deploy AWS Lambda & Connect Slack:** Implement a Python Lambda target that checks for `0.0.0.0/0` or `::/0` exposure on sensitive ports (`22`, `3389`, `-1`), extracts the actor's IAM ARN, and posts alerts via a Slack Webhook.