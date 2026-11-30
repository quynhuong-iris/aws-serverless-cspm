---
title: "Worklog Week 6"
date: 2026-10-19
weight: 6
chapter: false
pre: " <b> 1.6. </b> "
---

### Objectives for Week 6:

- Master event-driven serverless orchestration using **AWS Lambda**, **Amazon EventBridge**, and **Amazon SNS**.
- Build and verify an automated notification pipeline delivering compliance alerts from AWS Config to a Security Admin Gmail inbox.

### Tasks to be carried out this week:

| Day | Task | Start Date | Completion Date | Reference Material |
| --- | --- | --- | --- | --- |
| Mon | - Study **AWS Lambda** with Python (`boto3`): `event` and `context` objects, environment variables, and automatic CloudWatch Logs integration <br> - Compare synchronous vs. asynchronous invocation models | 19/10/2026 | 19/10/2026 | <https://cloudjourney.awsstudygroup.com/> |
| Tue | - Study **Amazon EventBridge**: default event bus, `Config Rules Compliance Change` event schema, and crafting Event Patterns to filter `NON_COMPLIANT` transitions | 20/10/2026 | 20/10/2026 | <https://cloudjourney.awsstudygroup.com/> |
| Wed | - Study **Amazon SNS**: Standard Topics, Email Subscription confirmation workflow, and SNS subject length limits (`100` characters) | 21/10/2026 | 21/10/2026 | <https://cloudjourney.awsstudygroup.com/> |
| Thu | - **Hands-on:** <br>&emsp; + Create the `cspm-security-alerts` SNS Topic and confirm the target Gmail subscription <br>&emsp; + Write a prototype Python Lambda function calling `sns.publish()` via `boto3` | 22/10/2026 | 22/10/2026 | <https://cloudjourney.awsstudygroup.com/> |
| Fri | - **Hands-on:** <br>&emsp; + Create an EventBridge Rule matching `aws.config` compliance changes filtered by `complianceType: ["NON_COMPLIANT"]` <br>&emsp; + Verify end-to-end delivery from EventBridge → Lambda → SNS → Gmail | 23/10/2026 | 23/10/2026 | <https://cloudjourney.awsstudygroup.com/> |

### Achievements in Week 6:

- Mastered EventBridge Event Pattern filtering to suppress non-actionable `COMPLIANT` events and prevent alert fatigue.
- Configured and verified the `cspm-security-alerts` SNS notification channel to Gmail.
- Established the event-driven backbone required to connect custom rule evaluation and alert formatting functions.
