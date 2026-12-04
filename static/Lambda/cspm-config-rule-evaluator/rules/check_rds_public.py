def evaluate(config_item: dict, rule_parameters: dict) -> tuple[str, str]:
    config = config_item.get("configuration") or {}

    if config.get("dBInstanceStatus") == "deleting":
        return "NOT_APPLICABLE", "RDS instance is currently being deleted."

    if config.get("publiclyAccessible") is True:
        return "NON_COMPLIANT", "RDS instance has PubliclyAccessible set to True."

    return "COMPLIANT", "RDS instance is not publicly accessible (PubliclyAccessible=False)."