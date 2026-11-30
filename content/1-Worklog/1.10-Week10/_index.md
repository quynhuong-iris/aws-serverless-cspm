---
title: "Worklog Week 10"
date: 2026-11-16
weight: 10
chapter: false
pre: " <b> 1.10. </b> "
---

### Objectives for Week 10:

- Execute a comprehensive QA test suite across all four custom rules, covering state transitions, email delivery, and `Exempt=true` bypass logic.
- Harden IAM Execution Roles per Lambda function and audit operational costs against AWS Budgets.

### Tasks to be carried out this week:

| Day | Task | Start Date | Completion Date | Reference Material |
| --- | --- | --- | --- | --- |
| Mon | - Author structured test cases for all four rule modules (`TC-EC2`, `TC-RDS`, `TC-S3`, `TC-SG`) covering `COMPLIANT`, `NON_COMPLIANT`, remediation, and `Exempt=true` scenarios | 16/11/2026 | 16/11/2026 | |
| Tue | - Execute live validation in `us-east-1`, enforcing clean `COMPLIANT` baseline resets prior to injecting misconfigurations so `ComplianceChangeNotification` events reliably trigger alerts | 17/11/2026 | 17/11/2026 | |
| Wed | - Separate and tighten IAM Execution Roles for both Lambda functions: <br>&emsp; + `Lambda: Rule Evaluator` scoped to read-only inspection and `config:PutEvaluations` <br>&emsp; + `Lambda: Alert Formatter` scoped strictly to `sns:Publish` on `cspm-security-alerts` | 18/11/2026 | 18/11/2026 | |
| Thu | - **Hands-on:** <br>&emsp; + Audit centralized `Execution Logs` in **Amazon CloudWatch Logs** for both functions to ensure clean, non-sensitive logging <br>&emsp; + Review recorded Configuration Item counts against **AWS Budgets** thresholds | 19/11/2026 | 19/11/2026 | |
| Fri | - **Hands-on:** <br>&emsp; + Run full regression tests across all four rules after IAM hardening <br>&emsp; + Resolve edge cases and freeze the stable release codebase | 20/11/2026 | 20/11/2026 | |

### Achievements in Week 10:

- Validated that all misconfiguration scenarios reliably trigger Gmail alerts while `Exempt=true` resources are cleanly bypassed without generating false-positive emails.
- Enforced granular Least Privilege IAM policies across all serverless components.
- Confirmed stable system performance with AWS Config costs well within AWS Budgets limits.