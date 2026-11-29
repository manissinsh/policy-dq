from pathlib import Path

from policy_dq.api import validate_file
from policy_dq.mcp.client import load_mcp_rules

ROOT = Path(__file__).resolve().parents[2]


def test_json_input_local_rules(tmp_path: Path) -> None:
    report = validate_file(ROOT / "sample_data/valid.json", ROOT / "sample_rules/customer-policy.yaml")
    assert report.passed is True
    assert report.row_count == 2


def test_mocked_mcp_resource_loads_rules() -> None:
    rules = load_mcp_rules("mcp://policy-dq/customer-standard")
    assert rules["name"] == "Customer standard policy"
    assert len(rules["rules"]) == 3


def test_mcp_backed_validation(tmp_path: Path) -> None:
    report = validate_file(ROOT / "sample_data/invalid.csv", "mcp://policy-dq/customer-standard")
    assert report.passed is False
    assert report.finding_count if hasattr(report, "finding_count") else report.findings


def test_invalid_json_local_rules() -> None:
    report = validate_file(ROOT / "sample_data/invalid.json", ROOT / "sample_rules/customer-policy.yaml")
    assert report.passed is False
    assert report.findings
