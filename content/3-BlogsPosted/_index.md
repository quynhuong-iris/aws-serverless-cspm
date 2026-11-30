---
title: "Published Blogs"
date: 2026-11-30
weight: 3
chapter: false
pre: " <b> 3. </b> "
---

Below is a summary of the technical blog posts sharing hands-on AWS cloud security practices that I published on the [AWS Study Group](https://www.facebook.com/groups/awsstudygroupfcj) community:

### [Blog 1 - ACCESSING PRIVATE EC2 INSTANCES VIA AWS SSM SESSION MANAGER](3.1-Blog1/)
This post introduces how to connect directly to EC2 instances residing in a Private Subnet using AWS Systems Manager (SSM) Session Manager without deploying a Bastion Host, opening SSH port `22`, or managing `.pem` key files. It leverages outbound HTTPS (`443`) reverse connections, supports air-gapped networking via VPC Interface Endpoints, and streams audit logs to S3/CloudWatch Logs under a Zero Trust security model.

### [Blog 2 - BUILDING A SERVERLESS CSPM ON AWS WITH REAL-TIME SLACK ALERTS](3.2-Blog2/)
This post walks through building a lightweight, event-driven serverless CSPM pipeline using AWS CloudTrail, Amazon EventBridge, and AWS Lambda to detect high-risk changes—such as exposing ports `22`/`3389` to `0.0.0.0/0`, disabling S3 Block Public Access, or enabling public RDS access—and deliver real-time alerts to Slack within 5–15 seconds at minimal cost.