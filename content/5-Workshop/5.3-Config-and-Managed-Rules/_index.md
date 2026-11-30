---
title : "Configure AWS Config & Managed Rules"
date : 2026-11-30
weight : 3
chapter : false
pre : " <b> 5.3. </b> "
---

{{% notice note %}}
The system adopts a fully **Serverless** architecture where services communicate directly over the **AWS managed network**. A **Gateway Endpoint** is not deployed in the current phase.
{{% /notice %}}

#### 5.3.1. Enable the AWS Config Recorder

In this step, you will configure the **AWS Config** recorder in the **N. Virginia (`us-east-1`)** region to continuously monitor configuration changes across four target resource types and archive configuration snapshots to **`config-bucket-293280994984`**.

1. Open the **AWS Config** console in **`us-east-1`** and choose **Settings** in the left navigation pane (or click **Get started** if enabling for the first time):

![AWS Config settings console](https://github.com/quynhuong-iris/aws-serverless-cspm/blob/main/static/images/5-Workshop/5.3-Config-and-Managed-Rules/aws_config_settings_edit.png.png)

2. On the recorder and delivery channel configuration screen, set the following options:
+ **Recording strategy:** Choose **Record specific resource types** and select the four monitored resource types:
  - `AWS::EC2::Instance` (Amazon EC2)
  - `AWS::EC2::SecurityGroup` (Security Groups)
  - `AWS::S3::Bucket` (Amazon S3)
  - `AWS::RDS::DBInstance` (Amazon RDS)
+ **Recording frequency:** Choose **Continuous recording** so configuration changes are captured immediately.

+ **IAM role:** Select the AWS Config service-linked role to allow reading resource configurations and delivering snapshots.
+ **Delivery channel:** Choose the existing S3 bucket **`config-bucket-293280994984`** created during the prerequisite step.


3. Click **Save** / **Confirm** and verify that the recorder status displays **Recording is on**.

---

#### 5.3.2. Enable 5 AWS Managed Rules

Once the recorder is active, add five AWS Managed Rules to enforce baseline security posture checks across your AWS account and infrastructure:

1. In the left navigation pane of **AWS Config**, choose **Rules** → click **Add rule**.
2. Select **Add AWS managed rule**, search for each rule below, keep the default parameters, and add all five rules:

| No. | Rule Name | Compliance Check Objective |
| :-: | :--- | :--- |
| 1 | `ec2-instance-no-public-ip` | Checks whether EC2 instances do not have a public IP address assigned |
| 2 | `db-instance-backup-enabled` | Checks whether RDS DB instances have automated backups enabled |
| 3 | `s3-bucket-versioning-enabled` | Checks whether versioning is enabled for S3 buckets |
| 4 | `iam-password-policy` | Checks whether the account IAM password policy meets baseline complexity requirements |
| 5 | `root-account-mfa-enabled` | Checks whether Multi-Factor Authentication (MFA) is enabled for the root user |


3. Return to the **Rules** dashboard and verify that all five AWS Managed Rules are active:

![Five AWS Managed Rules active](https://github.com/quynhuong-iris/aws-serverless-cspm/blob/main/static/images/5-Workshop/5.3-Config-and-Managed-Rules/aws_config_rules.png)
