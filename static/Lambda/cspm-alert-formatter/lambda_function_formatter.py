import os
import boto3
from datetime import datetime, timezone, timedelta

sns = boto3.client("sns")
SNS_TOPIC_ARN = os.environ["SNS_TOPIC_ARN"]

RESOURCE_METADATA = {
    "AWS::RDS::DBInstance": {
        "severity": "CRITICAL",
        "title": "RDS Instance Publicly Accessible",
        "remediation": (
            "1. Open AWS RDS Console -> Select the DB instance -> Modify.\n"
            "2. Under Connectivity, set 'Publicly accessible' to No.\n"
            "3. Move the instance to private subnets and restrict its Security Group."
        ),
    },
    "AWS::S3::Bucket": {
        "severity": "CRITICAL",
        "title": "S3 Bucket Public Exposure Risk",
        "remediation": (
            "1. Open AWS S3 Console -> Select bucket -> Permissions.\n"
            "2. Turn ON all 4 'Block public access' settings.\n"
            "3. Remove any Bucket Policy statement with Principal '*' or public ACL grants."
        ),
    },
    "AWS::EC2::SecurityGroup": {
        "severity": "HIGH",
        "title": "Security Group Unrestricted Sensitive Ports",
        "remediation": (
            "1. Open AWS EC2 Console -> Security Groups -> Inbound rules.\n"
            "2. Remove 0.0.0.0/0 and ::/0 rules on ports 22, 3389, or All Traffic (-1).\n"
            "3. Restrict access to trusted office/VPN CIDRs or use AWS SSM Session Manager."
        ),
    },
    "AWS::EC2::Instance": {
        "severity": "MEDIUM",
        "title": "EC2 Instance Missing Required Tags",
        "remediation": (
            "1. Open AWS EC2 Console -> Select instance -> Tags -> Manage tags.\n"
            "2. Add non-empty values for: Owner, Environment, Project.\n"
            "3. If exempted, add tag SecurityException = Approved."
        ),
    },
}


def format_timestamps(iso_str: str) -> str:
    try:
        dt = datetime.fromisoformat(iso_str.replace("Z", "+00:00"))
        vn_time = dt.astimezone(timezone(timedelta(hours=7))).strftime(
            "%d/%m/%Y %H:%M:%S GMT+7"
        )
        utc_time = dt.astimezone(timezone.utc).strftime("%H:%M:%S UTC")
        return f"{vn_time} ({utc_time})"
    except Exception:
        return iso_str


def lambda_handler(event, context):
    detail = event.get("detail", {})
    eval_res = detail.get("newEvaluationResult", {})

    rule = detail.get("configRuleName", "Unknown")
    resource_id = detail.get("resourceId", "Unknown")
    resource_type = detail.get("resourceType", "Unknown")
    compliance = eval_res.get("complianceType", "NON_COMPLIANT")
    annotation = (
        eval_res.get("annotation")
        or "No additional details provided by AWS Config."
    )
    account = detail.get("awsAccountId", event.get("account", "Unknown"))
    region = detail.get("awsRegion", event.get("region", "us-east-1"))
    timestamp = format_timestamps(event.get("time", ""))

    meta = RESOURCE_METADATA.get(
        resource_type,
        {
            "severity": "MEDIUM",
            "title": "AWS Config Compliance Violation",
            "remediation": "Open the AWS Config link below to review and remediate the resource.",
        },
    )

    console_url = (
        f"https://{region}.console.aws.amazon.com/config/home"
        f"?region={region}#/rules/details?configRuleName={rule}"
    )

    raw_subject = f"[{meta['severity']}] {meta['title']} - {resource_id}"
    subject = raw_subject.encode("ascii", "ignore").decode("ascii")[:99]

    message = (
        f"[{meta['severity']}] {meta['title']} on {resource_id} ({region})\n"
        f"==================================================\n\n"
        f"VIOLATION SUMMARY\n"
        f"--------------------------------------------------\n"
        f"• Status       : {compliance}\n"
        f"• Rule Name    : {rule}\n"
        f"• Resource ID  : {resource_id}\n"
        f"• Resource Type: {resource_type}\n"
        f"• Reason       : {annotation}\n\n"
        f"RECOMMENDED REMEDIATION\n"
        f"--------------------------------------------------\n"
        f"{meta['remediation']}\n\n"
        f"ENVIRONMENT & ACTION\n"
        f"--------------------------------------------------\n"
        f"• AWS Account  : {account}\n"
        f"• Region       : {region}\n"
        f"• Detected At  : {timestamp}\n"
        f"• AWS Console  : {console_url}\n"
    )

    response = sns.publish(
        TopicArn=SNS_TOPIC_ARN,
        Subject=subject,
        Message=message,
    )
    return {"status": "sent", "messageId": response["MessageId"]}