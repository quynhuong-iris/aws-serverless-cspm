import json
import logging
import boto3

from rules import (
    check_ec2_required_tags,
    check_rds_public,
    check_s3_public,
    check_sg_open_ports,
)

logger = logging.getLogger()
logger.setLevel(logging.INFO)

config_client = boto3.client("config")
MAX_ANNOTATION_LEN = 256

RULE_ROUTER = {
    "AWS::S3::Bucket": check_s3_public.evaluate,
    "AWS::EC2::SecurityGroup": check_sg_open_ports.evaluate,
    "AWS::EC2::Instance": check_ec2_required_tags.evaluate,
    "AWS::RDS::DBInstance": check_rds_public.evaluate,
}


def _truncate_annotation(text: str) -> str:
    if len(text) <= MAX_ANNOTATION_LEN:
        return text
    return text[: MAX_ANNOTATION_LEN - 3] + "..."


def _is_exempt(config_item: dict) -> bool:
    tags = config_item.get("tags") or {}
    return str(tags.get("SecurityException", "")).strip() == "Approved"


def lambda_handler(event, context):
    invoking_event = json.loads(event["invokingEvent"])
    rule_parameters = json.loads(event.get("ruleParameters") or "{}")
    config_item = invoking_event.get("configurationItem")

    if not config_item:
        logger.warning(
            "Skipping event without configurationItem: %s",
            invoking_event.get("messageType"),
        )
        return {"status": "skipped"}

    resource_type = config_item["resourceType"]
    resource_id = config_item["resourceId"]
    item_status = config_item.get("configurationItemStatus")

    if item_status in ("ResourceDeleted", "ResourceDeletedNotRecorded"):
        compliance_type, annotation = "NOT_APPLICABLE", "Resource has been deleted."
    elif _is_exempt(config_item):
        compliance_type, annotation = (
            "NOT_APPLICABLE",
            "Exempted via tag SecurityException=Approved.",
        )
    elif resource_type not in RULE_ROUTER:
        compliance_type, annotation = (
            "NOT_APPLICABLE",
            f"Unsupported resource type: {resource_type}.",
        )
    else:
        evaluator = RULE_ROUTER[resource_type]
        compliance_type, annotation = evaluator(config_item, rule_parameters)

    evaluation = {
        "ComplianceResourceType": resource_type,
        "ComplianceResourceId": resource_id,
        "ComplianceType": compliance_type,
        "Annotation": _truncate_annotation(annotation),
        "OrderingTimestamp": config_item["configurationItemCaptureTime"],
    }

    logger.info("Evaluation result: %s", json.dumps(evaluation))

    # Allow testing directly in the Lambda Console without a live AWS Config token
    if event.get("resultToken") == "TEST_MODE":
        return evaluation

    config_client.put_evaluations(
        Evaluations=[evaluation],
        ResultToken=event["resultToken"],
    )
    return evaluation