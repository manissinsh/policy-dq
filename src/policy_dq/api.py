from pathlib import Path

from .models import SEVERITY_RANK, Severity, ValidationReport
from .parsers.data import parse_data_file
from .rules.loader import load_rules
from .validators.engine import validate_rows


def validate_file(
    input_file: str | Path,
    rules_source: str | Path,
    threshold: Severity = "error",
) -> ValidationReport:
    if threshold not in SEVERITY_RANK:
        raise ValueError(f"Unknown severity threshold: {threshold}")
    rows = parse_data_file(input_file)
    rules = load_rules(rules_source)
    findings = validate_rows(rows, rules)
    failed = any(SEVERITY_RANK[finding.severity] >= SEVERITY_RANK[threshold] for finding in findings)
    return ValidationReport(
        input_file=str(input_file),
        rules_source=str(rules_source),
        passed=not failed,
        threshold=threshold,
        findings=findings,
        row_count=len(rows),
    )
