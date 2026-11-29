import json
from pathlib import Path
from typing import Any

import yaml

from ..mcp.client import load_mcp_rules


def load_rules(source: str | Path) -> dict[str, Any]:
    text_source = str(source)
    if text_source.startswith("mcp://"):
        return load_mcp_rules(text_source)

    path = Path(source)
    if not path.exists():
        raise FileNotFoundError(f"Rules file not found: {path}")
    if path.suffix.lower() == ".json":
        with path.open("r", encoding="utf-8") as handle:
            rules = json.load(handle)
    elif path.suffix.lower() in {".yaml", ".yml"}:
        with path.open("r", encoding="utf-8") as handle:
            rules = yaml.safe_load(handle)
    else:
        raise ValueError(f"Unsupported rules format: {path.suffix or '(none)'}")
    if not isinstance(rules, dict):
        raise TypeError("Rules file must contain an object at the top level")
    return rules
