import json
from pathlib import Path

from policy_dq.cli import main

ROOT = Path(__file__).resolve().parents[2]


def test_valid_csv_cli(tmp_path: Path) -> None:
    exit_code = main(["validate", str(ROOT / "sample_data/valid.csv"), "--rules", str(ROOT / "sample_rules/customer-policy.yaml"), "--output-dir", str(tmp_path)])
    assert exit_code == 0
    assert (tmp_path / "report.json").exists()
    assert (tmp_path / "report.md").exists()


def test_invalid_csv_cli(tmp_path: Path) -> None:
    exit_code = main(["validate", str(ROOT / "sample_data/invalid.csv"), "--rules", str(ROOT / "sample_rules/customer-policy.yaml"), "--output-dir", str(tmp_path)])
    assert exit_code == 1
    report = json.loads((tmp_path / "report.json").read_text(encoding="utf-8"))
    assert report["finding_count"] > 0


def test_summarize(tmp_path: Path, capsys) -> None:
    report = {"passed": True, "row_count": 2, "finding_count": 0, "findings": []}
    path = tmp_path / "report.json"
    path.write_text(json.dumps(report), encoding="utf-8")
    assert main(["summarize", str(path)]) == 0
    assert "Status: True" in capsys.readouterr().out
