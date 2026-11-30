---
title: "Accessing Private EC2 Instances via AWS SSM Session Manager"
date: 2026-11-30
weight: 1
chapter: false
pre: " <b> 3.1. </b> "
---

# ACCESSING PRIVATE EC2 INSTANCES VIA AWS SSM SESSION MANAGER

AWS Systems Manager (SSM) Session Manager enables you to connect directly to EC2 instances residing in a Private Subnet without deploying a Bastion Host, opening Port 22, or managing SSH `.pem` keys. It is an AWS best-practice approach that minimizes external attack surfaces, reduces operational costs, and centralizes access control under a Zero Trust security model.

### Key Takeaways:

- Operates on a reverse-connection mechanism: the SSM Agent on the EC2 instance initiates an Outbound HTTPS (Port 443) connection to the AWS SSM Service instead of opening inbound ports to external traffic.
- EC2 instances remain entirely inside a Private Subnet with no Public IP required, and the Security Group Inbound Rules table can remain completely empty (0 rules).
- Removes the risk of leaking or rotating `.pem` key files; all access sessions are centrally authenticated and authorized via AWS IAM or IAM Identity Center (SSO).
- Supports fully private, air-gapped connectivity without a NAT Gateway using three VPC Interface Endpoints (`ssm`, `ssmmessages`, `ec2messages`).
- Meets audit and compliance standards (ISO 27001, SOC 2) via Session Logging, streaming all executed commands to Amazon S3 or CloudWatch Logs (encrypted with AWS KMS).
- Quick to deploy by attaching an IAM Role containing the `AmazonSSMManagedInstanceCore` policy to the EC2 instance and connecting directly via the AWS Management Console or AWS CLI (`aws ssm start-session`).

This solution is particularly useful when engineering teams require frequent access to private infrastructure while maintaining strict security (for example, debugging backend servers directly, or using Port Forwarding to connect DBeaver/TablePlus to a private RDS database as a replacement for SSH tunneling through a Bastion Host).

---

### Architecture & Screenshots

![Architecture diagram for accessing Private EC2 via AWS SSM Session Manager](https://github.com/quynhuong-iris/aws-serverless-cspm/blob/main/static/images/Blog_1.png)


---

### Post Link

- **Post Link:** [View Original Post on Facebook](https://www.facebook.com/photo?fbid=2585332211963449&set=gm.2354467278651564&idorvanity=660548818043427)

---

### Implementation Guide

- **Quick Setup Summary:**
  1. Create an IAM Role for EC2 and attach the **`AmazonSSMManagedInstanceCore`** policy.
  2. Attach the newly created IAM Role to the EC2 instance inside a **Private Subnet** (no Public IP needed, 0 Inbound Security Group rules).
  3. Configure a NAT Gateway or create three VPC Interface Endpoints (`com.amazonaws.<region>.ssm`, `ssmmessages`, `ec2messages`).
  4. Open **AWS Systems Manager → Session Manager → Start session** (or run `aws ssm start-session --target <instance-id>`) to connect.
