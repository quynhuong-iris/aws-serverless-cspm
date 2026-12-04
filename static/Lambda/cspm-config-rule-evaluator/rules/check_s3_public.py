import json

PUBLIC_ACL_URIS = {
    "http://acs.amazonaws.com/groups/global/AllUsers",
    "http://acs.amazonaws.com/groups/global/AuthenticatedUsers",
}

PAB_FLAGS = (
    "blockPublicAcls",
    "ignorePublicAcls",
    "blockPublicPolicy",
    "restrictPublicBuckets",
)


def _parse_json_field(value) -> dict:
    if not value:
        return {}
    if isinstance(value, dict):
        return value
    if isinstance(value, str):
        try:
            return json.loads(value)
        except json.JSONDecodeError:
            return {}
    return {}


def _is_public_principal(principal) -> bool:
    if principal == "*":
        return True
    if isinstance(principal, dict):
        aws_principal = principal.get("AWS")
        if aws_principal == "*":
            return True
        if isinstance(aws_principal, list) and "*" in aws_principal:
            return True
    return False


def _has_public_bucket_policy(supp_config: dict) -> bool:
    policy_wrapper = _parse_json_field(
        supp_config.get("BucketPolicy") or supp_config.get("bucketPolicy")
    )
    policy_doc = _parse_json_field(policy_wrapper.get("policyText"))
    statements = policy_doc.get("Statement") or []
    if isinstance(statements, dict):
        statements = [statements]

    for stmt in statements:
        if stmt.get("Effect") != "Allow":
            continue
        if _is_public_principal(stmt.get("Principal")) and not stmt.get("Condition"):
            return True
    return False


def _has_public_acl(supp_config: dict) -> bool:
    acl_data = _parse_json_field(
        supp_config.get("AccessControlList") or supp_config.get("accessControlList")
    )
    grants = acl_data.get("grantList") or acl_data.get("grants") or []
    for grant in grants:
        grantee = grant.get("grantee") or grant.get("Grantee") or {}
        uri = grantee.get("uri") or grantee.get("URI") or ""
        if uri in PUBLIC_ACL_URIS:
            return True
    return False


def _has_full_public_access_block(supp_config: dict) -> bool:
    pab = _parse_json_field(
        supp_config.get("PublicAccessBlockConfiguration")
        or supp_config.get("publicAccessBlockConfiguration")
    )
    return all(pab.get(flag) is True for flag in PAB_FLAGS)


def evaluate(config_item: dict, rule_parameters: dict) -> tuple[str, str]:
    supp_config = config_item.get("supplementaryConfiguration") or {}
    reasons = []

    if _has_public_bucket_policy(supp_config):
        reasons.append("Bucket policy allows public access (*)")

    if _has_public_acl(supp_config):
        reasons.append("Bucket ACL grants permissions to AllUsers/AuthenticatedUsers")

    if not _has_full_public_access_block(supp_config):
        reasons.append("Block Public Access is not fully enabled")

    if reasons:
        return "NON_COMPLIANT", f"S3 bucket has public exposure risks: {'; '.join(reasons)}."

    return "COMPLIANT", "S3 bucket has full Block Public Access enabled and no public policy or ACL."