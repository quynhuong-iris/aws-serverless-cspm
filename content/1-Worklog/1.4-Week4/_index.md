---
title: "Worklog Week 4"
date: 2026-10-05
weight: 4
chapter: false
pre: " <b> 1.4. </b> "
---

### Objectives for Week 4:

- Master data protection controls across Amazon S3 object storage and Amazon RDS relational databases.
- Pinpoint exact configuration attributes responsible for public exposure on S3 Buckets and RDS DB Instances for automated compliance checks.

### Tasks to be carried out this week:

| Day | Task | Start Date | Completion Date | Reference Material |
| --- | --- | --- | --- | --- |
| Mon | - Study Amazon S3 access control layers: Block Public Access (bucket & account level), Bucket Policies, and ACLs <br> - Analyze real-world data exposure incidents caused by misconfigured public buckets | 05/10/2026 | 05/10/2026 | <https://cloudjourney.awsstudygroup.com/> |
| Tue | - Study server-side encryption (SSE-S3, SSE-KMS) and S3 Versioning to protect audit logs against tampering <br> - Design dedicated S3 bucket policies for centralized log delivery | 06/10/2026 | 06/10/2026 | <https://cloudjourney.awsstudygroup.com/> |
| Wed | - Study Amazon RDS security controls: `PubliclyAccessible` flag, DB Subnet Groups, storage encryption, and automated backups <br> - Evaluate risks of exposing database endpoints publicly | 07/10/2026 | 07/10/2026 | <https://cloudjourney.awsstudygroup.com/> |
| Thu | - **Hands-on:** <br>&emsp; + Create an S3 bucket with all four Block Public Access settings and Versioning enabled <br>&emsp; + Test access denial behavior when attempting to attach public read policies | 08/10/2026 | 08/10/2026 | <https://cloudjourney.awsstudygroup.com/> |
| Fri | - **Hands-on:** <br>&emsp; + Launch a test RDS DB Instance in private mode (`PubliclyAccessible = false`) <br>&emsp; + Inspect S3 and RDS configuration metadata via AWS CLI | 09/10/2026 | 09/10/2026 | <https://cloudjourney.awsstudygroup.com/> |

### Achievements in Week 4:

- Mastered how S3 Block Public Access overrides permissive Bucket Policies and ACLs to prevent accidental public leaks.
- Learned how to secure Amazon RDS instances by enforcing `PubliclyAccessible = false` and automated backups.
- Defined the four core AWS resource types for continuous posture monitoring: `AWS::S3::Bucket`, `AWS::EC2::Instance`, `AWS::EC2::SecurityGroup`, and `AWS::RDS::DBInstance`.