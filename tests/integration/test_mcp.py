from pathlib import Path

from policy_dq.api import validate_file
from policy_dq.mcp.client import load_mcp_rules

ROOT = Path(__file__).resolve().parents[2]


def test_mcp_resource_loading() -> None:
    rules = load_mcp_rules("mcp://policy-dq/customer-standard")
    assert rules["name"] == "Customer standard policy"
    assert len(rules["rules"]) == 3


def test_mcp_backed_validation() -> None:
    report = validate_file(ROOT / "sample_data/invalid.csv", "mcp://policy-dq/customer-standard")
    assert report.passed is False
    assert report.findings
