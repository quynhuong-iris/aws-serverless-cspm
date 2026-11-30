---
title: "Worklog Week 2"
date: 2026-09-21
weight: 2
chapter: false
pre: " <b> 1.2. </b> "
---

### Objectives for Week 2:

- Establish strict identity and access governance using AWS IAM based on the Principle of Least Privilege.
- Set up proactive FinOps guardrails using AWS Budgets to monitor account-wide cost and usage from the start.

### Tasks to be carried out this week:

| Day | Task | Start Date | Completion Date | Reference Material |
| --- | --- | --- | --- | --- |
| Mon | - Harden the AWS Root account: enable MFA and ensure zero active Root access keys <br> - Study IAM building blocks: Users, Groups, Roles, and Policy types | 21/09/2026 | 21/09/2026 | <https://cloudjourney.awsstudygroup.com/> |
| Tue | - Analyze IAM JSON Policy anatomy (`Effect`, `Action`, `Resource`, `Condition`) <br> - Evaluate security risks caused by overly permissive wildcards (`*`) | 22/09/2026 | 22/09/2026 | <https://cloudjourney.awsstudygroup.com/> |
| Wed | - Study temporary security credentials via IAM Roles and AWS STS (`AssumeRole`) <br> - Explore IAM Access Analyzer to detect unintended external resource access | 23/09/2026 | 23/09/2026 | <https://cloudjourney.awsstudygroup.com/> |
| Thu | - **Hands-on:** <br>&emsp; + Create a dedicated administrative IAM user and configure a strong IAM Password Policy <br>&emsp; + Author custom least-privilege policies and validate permissions using IAM Policy Simulator | 24/09/2026 | 24/09/2026 | <https://cloudjourney.awsstudygroup.com/> |
| Fri | - **Hands-on:** <br>&emsp; + Configure **AWS Budgets** with automated email thresholds sent to Gmail <br>&emsp; + Enable IAM Access Analyzer and inspect initial findings | 25/09/2026 | 25/09/2026 | <https://cloudjourney.awsstudygroup.com/> |

### Achievements in Week 2:

- Secured the Root user with MFA and transitioned daily operations to scoped IAM identities.
- Gained proficiency in writing granular JSON IAM policies and validating effective permissions via IAM Policy Simulator.
- Deployed **AWS Budgets** to track `Cost & Usage Data`, establishing a FinOps safety net for upcoming lab and project workloads.