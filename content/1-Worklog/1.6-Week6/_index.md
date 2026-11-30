---
title: "Week 6 Worklog"
date: 2024-01-01
weight: 1
chapter: false
pre: " <b> 1.6. </b> "
---
{{% notice warning %}} 
⚠️ **Note:** The following information is for reference purposes only. Please **do not copy verbatim** for your own report, including this warning.
{{% /notice %}}


### Week 6 Objectives:

* Connect and get acquainted with members of First Cloud AI Journey.
* Understand basic AWS services, how to use the console & CLI.

### Tasks to be carried out this week:
| Day | Task                                                                                                                                                                                                   | Start Date | Completion Date | Refer---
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
- Established the event-driven backbone required to connect custom rule evaluation and alert formatting functions.ence Material                        |
| --- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | ---------- | --------------- | ----------------------------------------- |
| 2   | - Get acquainted with FCAJ members <br> - Read and take note of internship unit rules and regulations                                                                                                   | 08/11/2025 | 08/11/2025      |
| 3   | - Learn about AWS and its types of services <br>&emsp; + Compute <br>&emsp; + Storage <br>&emsp; + Networking <br>&emsp; + Database <br>&emsp; + ... <br>                                              | 08/12/2025 | 08/12/2025      | <https://cloudjourney.awsstudygroup.com/> |
| 4   | - Create AWS Free Tier account <br> - Learn about AWS Console & AWS CLI <br> - **Practice:** <br>&emsp; + Create AWS account <br>&emsp; + Install & configure AWS CLI <br> &emsp; + How to use AWS CLI | 08/13/2025 | 08/13/2025      | <https://cloudjourney.awsstudygroup.com/> |
| 5   | - Learn basic EC2: <br>&emsp; + Instance types <br>&emsp; + AMI <br>&emsp; + EBS <br>&emsp; + ... <br> - SSH connection methods to EC2 <br> - Learn about Elastic IP   <br>                            | 08/14/2025 | 08/15/2025      | <https://cloudjourney.awsstudygroup.com/> |
| 6   | - **Practice:** <br>&emsp; + Launch an EC2 instance <br>&emsp; + Connect via SSH <br>&emsp; + Attach an EBS volume                                                                                     | 08/15/2025 | 08/15/2025      | <https://cloudjourney.awsstudygroup.com/> |


### Week 6 Achievements:

* Understood what AWS is and mastered the basic service groups: 
  * Compute
  * Storage
  * Networking 
  * Database
  * ...

* Successfully created and configured an AWS Free Tier account.

* Became familiar with the AWS Management Console and learned how to find, access, and use services via the web interface.

* Installed and configured AWS CLI on the computer, including:
  * Access Key
  * Secret Key
  * Default Region
  * ...

* Used AWS CLI to perform basic operations such as:

  * Check account & configuration information
  * Retrieve the list of regions
  * View EC2 service
  * Create and manage key pairs
  * Check information about running services
  * ...

* Acquired the ability to connect between the web interface and CLI to manage AWS resources in parallel.
* ...
