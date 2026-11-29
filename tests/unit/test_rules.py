from pathlib import Path

import pytest

from policy_dq.rules.loader import load_rules


def test_load_json_rules(tmp_path: Path) -> None:
    path = tmp_path / "rules.json"
    path.write_text('{"rules": [{"type": "required", "field": "id"}]}', encoding="utf-8")
    assert load_rules(path)["rules"][0]["field"] == "id"


def test_load_yaml_rules(tmp_path: Path) -> None:
    path = tmp_path / "rules.yaml"
    path.write_text("rules:\n  - type: required\n    field: id\n", encoding="utf-8")
    assert load_rules(path)["rules"][0]["type"] == "required"


def test_load_rules_rejects_unknown_extension(tmp_path: Path) -> None:
    path = tmp_path / "rules.txt"
    path.write_text("rules: []", encoding="utf-8")
    with pytest.raises(ValueError, match="Unsupported"):
        load_rules(path)
