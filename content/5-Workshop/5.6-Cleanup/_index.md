---
title : "Resource Cleanup"
date : 2026-11-30
weight : 6
chapter : false
pre : " <b> 5.6. </b> "
---

#### Resource Cleanup

Congratulations on completing this workshop on building a serverless Cloud Security Posture Management system (**Event-Driven Serverless CSPM**)!

In this workshop, you successfully implemented an automated real-time misconfiguration detection and alerting pipeline in the **N. Virginia (`us-east-1`)** region:

+ Enabled **AWS Config** to continuously record 4 critical resource groups and concurrently evaluate 9 compliance rules (comprising 5 AWS Managed Rules and 4 Custom Python Rules).
+ Built an automated event routing pipeline from **AWS Config** through **Amazon EventBridge**, formatted payloads using **AWS Lambda**, and delivered detailed alerts to the administrator's inbox via **Amazon SNS**.

{{% notice note %}}
To avoid unintended ongoing charges (especially from the EC2 virtual machine and RDS database) and prevent service dependency conflicts, perform the cleanup strictly following the 3 phases below.
{{% /notice %}}

#### Cleanup Resource Inventory (JSON Manifest)

The following JSON structure summarizes all actual resource identifiers provisioned throughout the workshop for reference during deletion:

```json
{
  "region": "us-east-1",
  "cleanup_phases": {
    "phase_1_test_resources": {
      "ec2_instances": ["demo-cspm-ec2"],
      "rds_instances": ["database-1-instance-1"],
      "s3_buckets": ["demo-cspm-s3"],
      "security_groups": ["demo-cspm-ssh-open"]
    },
    "phase_2_cspm_pipeline": {
      "lambda_functions": [
        "cspm-config-rule-evaluator",
        "cspm-alert-formatter"
      ],
      "config_rules": [
        "ec2-instance-no-public-ip",
        "db-instance-backup-enabled",
        "s3-bucket-versioning-enabled",
        "iam-password-policy",
        "root-account-mfa-enabled",
        "check-ec2-tags",
        "check-rds-public",
        "check-s3-public",
        "check-sg-ports"
      ],
      "aws_config": ["default-recorder", "default-delivery-channel"],
      "eventbridge_rules": ["cspm-config-noncompliant-alert"],
      "sns_topics": ["cspm-security-alerts"]
    },
    "phase_3_base_infrastructure": {
      "s3_buckets": ["config-bucket-293280994984"],
      "iam_roles": [
        "cspm-config-rule-lambda-role",
        "cspm-alert-formatter-role-wq23y298"
      ]
    }
  }
}