DEFAULT_REQUIRED_TAGS = ("Owner", "Environment", "Project")


def _get_required_tag_keys(rule_parameters: dict) -> list[str]:
    raw_tags = rule_parameters.get("requiredTags", "")
    if not raw_tags:
        return list(DEFAULT_REQUIRED_TAGS)
    return [tag.strip() for tag in str(raw_tags).split(",") if tag.strip()]


def _extract_tags(config_item: dict) -> dict[str, str]:
    # Prefer standard top-level tags dictionary from AWS Config
    top_tags = config_item.get("tags")
    if isinstance(top_tags, dict) and top_tags:
        return top_tags

    # Fallback to list-style tags inside configuration if present
    config_tags = (config_item.get("configuration") or {}).get("tags") or []
    return {
        item["key"]: item.get("value", "")
        for item in config_tags
        if isinstance(item, dict) and "key" in item
    }


def evaluate(config_item: dict, rule_parameters: dict) -> tuple[str, str]:
    config = config_item.get("configuration") or {}
    state_name = (config.get("state") or {}).get("name")

    if state_name == "terminated":
        return "NOT_APPLICABLE", "EC2 instance is in terminated state."

    tags = _extract_tags(config_item)
    required_keys = _get_required_tag_keys(rule_parameters)

    missing_or_empty = [
        key for key in required_keys if not str(tags.get(key, "")).strip()
    ]

    if missing_or_empty:
        return (
            "NON_COMPLIANT",
            f"EC2 instance is missing or has empty required tags: {', '.join(missing_or_empty)}.",
        )

    return (
        "COMPLIANT",
        f"EC2 instance has all required tags ({', '.join(required_keys)}).",
    )