import json
from pathlib import Path


def load_config(config_path):
    """
    Load configuration from config.json.
    """

    config_path = Path(config_path)

    if not config_path.exists():
        raise FileNotFoundError(f"Config file not found: {config_path}")

    with open(config_path, "r", encoding="utf-8") as file:
        return json.load(file)


def project_candidate(candidate, config):
    """
    Creates the final output according to config.json.
    """

    projected = {}

    include_confidence = config.get("include_confidence", True)
    include_provenance = config.get("include_provenance", True)
    on_missing = config.get("on_missing", "null")

    for field in config.get("fields", []):

        path = field["path"]

        if path not in candidate:

            if on_missing == "omit":
                continue

            if on_missing == "null":
                projected[path] = None
                continue

            if on_missing == "error":
                raise ValueError(f"Missing required field: {path}")

        value = candidate[path]

        result = {
            "value": value["value"]
        }

        if include_confidence:
            result["confidence"] = value["confidence"]

        if include_provenance:
            result["sources"] = value["sources"]

        projected[path] = result

    return projected