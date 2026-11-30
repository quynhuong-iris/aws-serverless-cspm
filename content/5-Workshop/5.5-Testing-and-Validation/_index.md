---
title : "Provision Test Resources and End-to-End Validation"
date : 2026-11-30
weight : 5
chapter : false
pre : " <b> 5.5. </b> "
---

{{% notice warning %}}
All resources provisioned in this section are configured with **intentional security misconfigurations** (public access enabled, administrative ports exposed to the Internet, missing governance tags) to test the detection and alerting capabilities of the system. All of these resources will be deleted immediately after validation is completed in **Section 5.6**.
{{% /notice %}}

#### 5.5.1. Provision 4 Intentionally Non-Compliant Test Resources

In the **N. Virginia (`us-east-1`)** region, create four test resources sequentially corresponding to the four custom compliance rules configured earlier:

| No. | AWS Service | Resource Name | Intentional Misconfiguration | Violated Rule |
| :-: | :--- | :--- | :--- | :--- |
| 1 | **Amazon EC2** | `demo-cspm-ec2` | Launched a virtual machine without attaching required governance tags | `check-ec2-tags` |
| 2 | **Amazon RDS** | `database-1-instance-1` | Enabled the option allowing public access (**Public access: Yes**) | `check-rds-public` |
| 3 | **Amazon S3** | `demo-cspm-s3` | Disabled the block public access configuration (**Block all public access: Off**) | `check-s3-public` |
| 4 | **Security Group** | `demo-cspm-ssh-open` | Opened an inbound rule on SSH port (**TCP 22**) to all IP addresses (**`0.0.0.0/0`**) | `check-sg-ports` |

1. **Create the `demo-cspm-ec2` virtual machine:**
   + Open the **Amazon EC2** service → choose **Launch instance**.
   + Set the name to **`demo-cspm-ec2`**, select a Free tier eligible option, omit required governance tags, and click **Launch instance**.

![Launch demo-cspm-ec2 virtual machine](https://github.com/quynhuong-iris/aws-serverless-cspm/blob/main/static/images/5-Workshop/5.5-Testing-and-Validation/test1.png)

2. **Create the `database-1-instance-1` database:**
   + Open the **Amazon RDS** service → choose **Create database**.
   + Set the DB instance identifier to **`database-1-instance-1`**, under **Connectivity** select **Public access: Yes**, keep other settings at baseline defaults, and click **Create database**.

![Create database-1-instance-1 with Public access enabled](https://github.com/quynhuong-iris/aws-serverless-cspm/blob/main/static/images/5-Workshop/5.5-Testing-and-Validation/test2.png)

3. **Create the `demo-cspm-s3` storage bucket:**
   + Open the **Amazon S3** service → choose **Create bucket** named **`demo-cspm-s3`**.
   + Uncheck **Block all public access**, acknowledge the public access risk warning, and click **Create bucket**.

![Create demo-cspm-s3 bucket with public access enabled](https://github.com/quynhuong-iris/aws-serverless-cspm/blob/main/static/images/5-Workshop/5.5-Testing-and-Validation/test3.png)

4. **Create the `demo-cspm-ssh-open` Security Group:**
   + Open **Amazon EC2** → **Security Groups** → click **Create security group**.
   + Set the name to **`demo-cspm-ssh-open`**, add an **Inbound rule** allowing **SSH (TCP port 22)** from source **`0.0.0.0/0`**, and click **Create security group**.

![Create demo-cspm-ssh-open Security Group exposing port 22](tehttps://github.com/quynhuong-iris/aws-serverless-cspm/blob/main/static/images/5-Workshop/5.5-Testing-and-Validation/test4.png)

---

#### 5.5.2. End-to-End Pipeline Verification

After creating the four resources above, wait approximately **3–5 minutes** for the configuration recorder to capture the data, trigger the rule evaluation function, and route alerts through the event pipeline. Perform verification sequentially across the following three layers:

1. **Verify non-compliant status on the AWS Config dashboard:**
   + Open the **AWS Config** management console in **`us-east-1`** and choose **Rules** in the left navigation pane.
   + Check each of the four custom rules (`check-ec2-tags`, `check-rds-public`, `check-s3-public`, `check-sg-ports`) sequentially and verify that all four test resources are automatically flagged with the **`NON_COMPLIANT`** status.

![AWS Config flags 4 resources as NON_COMPLIANT](https://github.com/quynhuong-iris/aws-serverless-cspm/blob/main/static/images/5-Workshop/5.5-Testing-and-Validation/test5.png)

2. **Verify execution logs in Amazon CloudWatch Logs:**
   + Open the **Amazon CloudWatch** management console → choose **Log groups**.
   + Inspect the log group for **`/aws/lambda/cspm-config-rule-evaluator`** to confirm the function received the configuration event, accurately evaluated the non-compliance logic, and successfully called the evaluation reporting API.
   + Inspect the log group for **`/aws/lambda/cspm-alert-formatter`** to confirm the function was triggered by **Amazon EventBridge**, formatted the alert message, and published the payload to the **`cspm-security-alerts`** SNS topic without errors.

![Successful Lambda execution logs in CloudWatch Logs](https://github.com/quynhuong-iris/aws-serverless-cspm/blob/main/static/images/5-Workshop/5.5-Testing-and-Validation/test6_evaluator.png)
3. **Verify alert emails delivered to Gmail:**
   + Open the **Gmail** inbox subscribed to receive notifications from the **`cspm-security-alerts`** topic.
   + Confirm that the system delivered complete, detailed alert emails clearly displaying the violated rule name, resource ID, detection timestamp, and **`NON_COMPLIANT`** status.

![Security alert email automatically sent to Gmail inbox](https://github.com/quynhuong-iris/aws-serverless-cspm/blob/main/static/images/5-Workshop/5.5-Testing-and-Validation/test6_mail.png)
