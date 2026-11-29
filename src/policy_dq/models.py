from dataclasses import dataclass, field
from typing import Any, Literal

Severity = Literal["info", "warning", "error", "critical"]

SEVERITY_RANK = {"info": 0, "warning": 1, "error": 2, "critical": 3}


@dataclass(frozen=True)
class Finding:
    rule: str
    severity: Severity
    row: int | None
    field: str | None
    message: str

    def as_dict(self) -> dict[str, Any]:
        return {
            "rule": self.rule,
            "severity": self.severity,
            "row": self.row,
            "field": self.field,
            "message": self.message,
        }


@dataclass
class ValidationReport:
    input_file: str
    rules_source: str
    passed: bool
    threshold: Severity
    findings: list[Finding] = field(default_factory=list)
    row_count: int = 0

    def as_dict(self) -> dict[str, Any]:
        ordered = sorted(
            self.findings,
            key=lambda item: (
                item.row if item.row is not None else -1,
                item.field or "",
                item.rule,
                item.message,
            ),
        )
        return {
            "input_file": self.input_file,
            "rules_source": self.rules_source,
            "passed": self.passed,
            "threshold": self.threshold,
            "row_count": self.row_count,
            "finding_count": len(ordered),
            "findings": [finding.as_dict() for finding in ordered],
        }
