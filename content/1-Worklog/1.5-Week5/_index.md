---
title: "Worklog Week 5"
date: 2026-10-12
weight: 5
chapter: false
pre: " <b> 1.5. </b> "
---

### Objectives for Week 5:

- Master AWS auditing, logging, and continuous configuration compliance services (AWS Config, CloudTrail, CloudWatch).
- Deploy an AWS Config Recorder with an S3 Config History bucket and enable baseline AWS Managed Config Rules.

### Tasks to be carried out this week:

| Day | Task | Start Date | Completion Date | Reference Material |
| --- | --- | --- | --- | --- |
| Mon | - Study **AWS Config** internals: Configuration Recorder, Configuration Items (CIs), Delivery Channel, and Config History <br> - Analyze cost optimization strategies via selective resource type recording | 12/10/2026 | 12/10/2026 | <https://cloudjourney.awsstudygroup.com/> |
| Tue | - Study **AWS CloudTrail** and **Amazon CloudWatch Logs**: differentiate API activity auditing from resource configuration state snapshots | 13/10/2026 | 13/10/2026 | <https://cloudjourney.awsstudygroup.com/> |
| Wed | - Survey AWS Managed Config Rules for baseline account security hygiene | 14/10/2026 | 14/10/2026 | <https://cloudjourney.awsstudygroup.com/> |
| Thu | - **Hands-on:** <br>&emsp; + Create the dedicated `S3 Config Bucket` and enable AWS Config Recorder in `us-east-1` scoped to target resource types <br>&emsp; + Verify configuration history files delivered to S3 | 15/10/2026 | 15/10/2026 | <https://cloudjourney.awsstudygroup.com/> |
| Fri | - **Hands-on:** <br>&emsp; + Enable baseline AWS Managed Rules (`iam-password-policy`, `root-account-mfa-enabled`, `s3-bucket-versioning-enabled`, `db-instance-backup-enabled`, `ec2-instance-no-public-ip`) <br>&emsp; + Inspect initial `Compliant` and `Noncompliant` findings in the AWS Config console | 16/10/2026 | 16/10/2026 | <https://cloudjourney.awsstudygroup.com/> |

### Achievements in Week 5:

- Understood the lifecycle of a `ConfigurationItem` upon resource modification and how AWS Config asynchronously delivers history snapshots to S3.
- Deployed a cost-optimized AWS Config Recorder scoped strictly to critical resource types.
- Activated and interpreted baseline AWS Managed Rules, setting the stage for custom Python-based rule evaluation.