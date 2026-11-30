---
title: "Worklog Week 9"
date: 2026-11-09
weight: 9
chapter: false
pre: " <b> 1.9. </b> "
---

### Objectives for Week 9:

- Complete the remaining two custom compliance rules for storage and database layers: `check_s3_public.py` and `check_rds_public.py`.
- Build `Lambda: Alert Formatter` to transform raw EventBridge JSON payloads into structured, human-readable Gmail alerts via SNS.

### Tasks to be carried out this week:

| Day | Task | Start Date | Completion Date | Reference Material |
| --- | --- | --- | --- | --- |
| Mon | - Inspect `supplementaryConfiguration` and `configuration` payloads for `AWS::S3::Bucket` <br> - Implement `rules/check_s3_public.py` to validate `PublicAccessBlockConfiguration` and public exposure settings | 09/11/2026 | 09/11/2026 | |
| Tue | - Inspect `configuration.publiclyAccessible` attributes for `AWS::RDS::DBInstance` <br> - Implement `rules/check_rds_public.py` to flag publicly accessible RDS instances with `Exempt=true` tag support | 10/11/2026 | 10/11/2026 | |
| Wed | - Develop **`Lambda: Alert Formatter`** in Python to extract `configRuleName`, `resourceType`, `resourceId`, `annotation`, and `resultRecordedTime`, publishing formatted alerts via `sns:Publish` | 11/11/2026 | 11/11/2026 | |
| Thu | - **Hands-on:** <br>&emsp; + Deploy all four Custom Rules (`check-ec2-tags`, `check-rds-public`, `check-s3-public`, `check-sg-ports`) in AWS Config <br>&emsp; + Attach `Lambda: Alert Formatter` as the target of the EventBridge `NON_COMPLIANT` rule | 12/11/2026 | 12/11/2026 | |
| Fri | - **Hands-on:** <br>&emsp; + Test disabling S3 Block Public Access and enabling RDS Public Access <br>&emsp; + Verify formatted alert emails arriving in the `Security Admin (Gmail)` inbox | 13/11/2026 | 13/11/2026 | |

### Achievements in Week 9:

- Completed all four custom compliance rules (`EC2 Tags`, `SG Open Ports`, `S3 Public`, `RDS Public`) alongside baseline AWS Managed Rules.
- Deployed `Lambda: Alert Formatter`, replacing raw JSON dumps with clean, structured incident emails.
- Verified end-to-end execution across all 9 steps of the serverless CSPM pipeline.