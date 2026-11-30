---
title: "Worklog Week 1"
date: 2026-09-14
weight: 1
chapter: false
pre: " <b> 1.1. </b> "
---

### Objectives for Week 1:

- Onboard with the First Cloud AI Journey (FCAJ) team and align with internship workflows and reporting standards.
- Grasp AWS core infrastructure concepts, set up local CLI tooling, and understand the AWS Shared Responsibility Model from a security perspective.

### Tasks to be carried out this week:

| Day | Task | Start Date | Completion Date | Reference Material |
| --- | --- | --- | --- | --- |
| Mon | - Attend the kickoff orientation with mentors and FCAJ peers <br> - Review reporting guidelines, resource naming conventions, and lab account hygiene rules | 14/09/2026 | 14/09/2026 | |
| Tue | - Study AWS Global Infrastructure (Regions, Availability Zones, Edge Locations) <br> - Analyze the Shared Responsibility Model focusing on customer-managed service configurations | 15/09/2026 | 15/09/2026 | <https://cloudjourney.awsstudygroup.com/> |
| Wed | - Set up an AWS account for hands-on labs <br> - Install AWS CLI v2 and configure local named profiles <br> - **Hands-on:** <br>&emsp; + Configure credentials using `aws configure` <br>&emsp; + Verify active session identity via `aws sts get-caller-identity` | 16/09/2026 | 16/09/2026 | <https://cloudjourney.awsstudygroup.com/> |
| Thu | - Survey core infrastructure services from an operational and security lens: <br>&emsp; + Amazon EC2 (Instances, AMIs, EBS, Key Pairs) <br>&emsp; + Overview of Amazon S3 and Amazon RDS <br> - Explore AWS Resource Tagging strategies for governance | 17/09/2026 | 17/09/2026 | <https://cloudjourney.awsstudygroup.com/> |
| Fri | - **Hands-on:** <br>&emsp; + Launch a test EC2 instance in `us-east-1` <br>&emsp; + Connect via SSH and inspect instance metadata through AWS CLI <br>&emsp; + Terminate lab resources after testing to prevent unintended charges | 18/09/2026 | 18/09/2026 | <https://cloudjourney.awsstudygroup.com/> |

### Achievements in Week 1:

- Understood cloud security boundaries and why preventing resource misconfigurations is a primary customer responsibility.
- Configured a working AWS environment with AWS CLI v2 alongside the AWS Management Console.
- Executed core CLI commands to verify caller identities, query region availability, and manage EC2 lifecycles.
- Adopted consistent resource tagging and post-lab cleanup habits.