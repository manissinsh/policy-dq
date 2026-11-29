import tempfile
from pathlib import Path

from policy_dq.api import validate_file
from policy_dq.models import Finding, ValidationReport
from policy_dq.reporters.json_report import write_json_report
from policy_dq.reporters.markdown_report import write_markdown_report


def test_report_findings_are_deterministically_sorted(tmp_path) -> None:
    report = ValidationReport("input.csv", "rules.yaml", False, "error", [
        Finding("z", "error", 2, "b", "second"),
        Finding("a", "error", 1, "a", "first"),
    ], 2)
    findings = report.as_dict()["findings"]
    assert [item["rule"] for item in findings] == ["a", "z"]


def test_json_and_markdown_reports(tmp_path) -> None:
    report = ValidationReport("input.json", "rules.json", True, "error", [], 1)
    json_path = write_json_report(report, tmp_path)
    markdown_path = write_markdown_report(report, tmp_path)
    assert json_path.exists()
    assert markdown_path.exists()
    assert "Data Quality Report" in markdown_path.read_text(encoding="utf-8")


def test_severity_threshold() -> None:
    with tempfile.TemporaryDirectory() as directory:
        root = Path(directory)
        data = root / "data.json"
        rules = root / "rules.json"
        data.write_text('[{"age": 100}]', encoding="utf-8")
        rules.write_text('{"rules": [{"name":"age","type":"numeric_range","field":"age","max":99,"severity":"warning"}]}', encoding="utf-8")
        assert validate_file(data, rules, "critical").passed is True
        assert validate_file(data, rules, "warning").passed is False
