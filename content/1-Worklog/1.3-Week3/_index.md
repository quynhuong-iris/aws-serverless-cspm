---
title: "Worklog Week 3"
date: 2026-09-28
weight: 3
chapter: false
pre: " <b> 1.3. </b> "
---

### Objectives for Week 3:

- Master Amazon VPC network architecture and traffic filtering across subnet and instance boundaries.
- Deep-dive into Security Group misconfigurations (`0.0.0.0/0` exposure) to prepare for automated compliance rule development.

### Tasks to be carried out this week:

| Day | Task | Start Date | Completion Date | Reference Material |
| --- | --- | --- | --- | --- |
| Mon | - Study Amazon VPC design: CIDR planning, Public vs. Private Subnets <br> - Understand traffic routing via Route Tables, Internet Gateways, and NAT Gateways | 28/09/2026 | 28/09/2026 | <https://cloudjourney.awsstudygroup.com/> |
| Tue | - Compare Security Groups (Stateful) and Network ACLs (Stateless) <br> - Analyze attack surfaces created by exposing SSH (`22`), RDP (`3389`), or database ports to `0.0.0.0/0` | 29/09/2026 | 29/09/2026 | <https://cloudjourney.awsstudygroup.com/> |
| Wed | - Explore VPC Endpoints (Gateway & Interface) to keep AWS service traffic off the public internet <br> - Review VPC Flow Logs for network connection auditing | 30/09/2026 | 30/09/2026 | <https://cloudjourney.awsstudygroup.com/> |
| Thu | - **Hands-on:** <br>&emsp; + Build a multi-tier VPC (Public & Private Subnets) in `us-east-1` <br>&emsp; + Configure Route Tables and launch EC2 instances into target subnets | 01/10/2026 | 01/10/2026 | <https://cloudjourney.awsstudygroup.com/> |
| Fri | - **Hands-on:** <br>&emsp; + Simulate insecure Security Group rules (`0.0.0.0/0`) and remediate them to restricted CIDR ranges <br>&emsp; + Inspect Security Group JSON structures via `aws ec2 describe-security-groups` | 02/10/2026 | 02/10/2026 | <https://cloudjourney.awsstudygroup.com/> |

### Achievements in Week 3:

- Architected and deployed a segmented VPC separating public-facing and private workloads.
- Examined the JSON schema of Security Group `IpPermissions` via CLI, identifying exact patterns for detecting risky open ports.
- Clarified the containment relationship between Security Groups wrapping EC2 instances and subnet-level NACLs.