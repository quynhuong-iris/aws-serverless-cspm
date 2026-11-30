---
title : "Deploy Rule Evaluator Functions and Alerting Pipeline"
date : 2026-11-30
weight : 4
chapter : false
pre : " <b> 5.4. </b> "
---

In this section, you will deploy two serverless functions (**AWS Lambda**), configure 4 custom compliance rules in **AWS Config**, and set up an **Amazon EventBridge** event routing rule to automatically send alert notifications via **Amazon SNS** whenever a non-compliant resource is detected.

#### 5.4.1. Deploy the Rule Evaluator Function (`cspm-config-rule-evaluator`) and 4 Custom Rules

The **`cspm-config-rule-evaluator`** function receives resource configuration data from AWS Config, evaluates organization-specific security conditions (including bypassing evaluation if a resource is tagged with `Exempt=true`), and returns a `COMPLIANT` or `NON_COMPLIANT` evaluation result to AWS Config.

1. **Create the `cspm-config-rule-evaluator` Lambda function:**
   + Open the **AWS Lambda** console in the **`us-east-1`** region, choose **Create function** → **Author from scratch**.
   + **Function name:** `cspm-config-rule-evaluator`
   + **Runtime:** Python
   + **Execution role:** Choose **Use an existing role** and attach the **`cspm-config-rule-lambda-role`** role created in the prerequisite step.
   + Click **Create function**, paste the compliance evaluation source code into the editor, and click **Deploy**.

![Deploy cspm-config-rule-evaluator Lambda function](https://github.com/quynhuong-iris/aws-serverless-cspm/blob/main/static/images/5-Workshop/5.4-Lambda-and-Alerting/lambda1.png)

2. **Create 4 Custom Config Rules linked to the Lambda function:**
   + Open the **AWS Config** console → choose **Rules** → click **Add rule**.
   + Select **Create custom Lambda rule**, enter the details for **`cspm-config-rule-evaluator`**, and create the following 4 rules sequentially:

| No. | Rule Name | Resource Scope | Compliance Evaluation Condition |
| :-: | :--- | :--- | :--- |
| 1 | `check-ec2-tags` | `AWS::EC2::Instance` | Checks whether EC2 instances have all required governance tags attached |
| 2 | `check-rds-public` | `AWS::RDS::DBInstance` | Checks whether RDS databases do not have public accessibility (`PubliclyAccessible`) enabled |
| 3 | `check-s3-public` | `AWS::S3::Bucket` | Checks whether S3 buckets have all Block Public Access settings enabled |
| 4 | `check-sg-ports` | `AWS::EC2::SecurityGroup` | Checks whether Security Groups do not expose sensitive administrative ports (such as port 22) to `0.0.0.0/0` |

![List of 4 custom rules in AWS Config](https://github.com/quynhuong-iris/aws-serverless-cspm/blob/main/static/images/5-Workshop/5.4-Lambda-and-Alerting/lambda2.png)

---

#### 5.4.2. Deploy the Alert Formatter Function (`cspm-alert-formatter`) and EventBridge Rule

Whenever any rule (out of the 9 total rules, comprising 5 AWS Managed Rules and 4 Custom Rules) detects a non-compliant resource, **Amazon EventBridge** captures the compliance status change event and triggers the **`cspm-alert-formatter`** function to compile detailed alert information before publishing it to the **`cspm-security-alerts`** SNS topic.

1. **Create the `cspm-alert-formatter` Lambda function:**
   + In the **AWS Lambda** console, choose **Create function**.
   + **Function name:** `cspm-alert-formatter`
   + **Runtime:** Python
   + **Execution role:** Choose **Use an existing role** and attach the **`cspm-alert-formatter-role-wq23y298`** role.
   + Configure the environment variable pointing to the ARN of the **`cspm-security-alerts`** SNS topic, update the alert formatting source code, and click **Deploy**.

![Deploy cspm-alert-formatter Lambda function](https://github.com/quynhuong-iris/aws-serverless-cspm/blob/main/static/images/5-Workshop/5.4-Lambda-and-Alerting/lambda3.png)

2. **Create the `cspm-config-noncompliant-alert` event routing rule in Amazon EventBridge:**
   + Open the **Amazon EventBridge** console in the **`us-east-1`** region, choose **Rules** → click **Create rule**.
   + **Name:** `cspm-config-noncompliant-alert`
   + **Rule type:** Rule with an event pattern.
   + **Event pattern:** Configure the filter to capture events from the **`aws.config`** source with the **`Config Rules Compliance Change`** detail type when the new compliance status (`newEvaluationResult.complianceType`) is **`NON_COMPLIANT`**:

```json
{
  "source": ["aws.config"],
  "detail-type": ["Config Rules Compliance Change"],
  "detail": {
    "messageType": ["ComplianceChangeNotification"],
    "newEvaluationResult": {
      "complianceType": ["NON_COMPLIANT"]
    }
  }
}
