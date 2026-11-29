from pathlib import Path

from ..models import ValidationReport


def write_markdown_report(report: ValidationReport, output_dir: str | Path) -> Path:
    directory = Path(output_dir)
    directory.mkdir(parents=True, exist_ok=True)
    path = directory / "report.md"
    lines = [
        "# Data Quality Report",
        "",
        f"- **Status:** {'PASS' if report.passed else 'FAIL'}",
        f"- **Input:** `{report.input_file}`",
        f"- **Rules:** `{report.rules_source}`",
        f"- **Rows:** {report.row_count}",
        f"- **Threshold:** {report.threshold}",
        f"- **Findings:** {len(report.findings)}",
        "",
        "| Rule | Severity | Row | Field | Message |",
        "|---|---|---:|---|---|",
    ]
    for finding in sorted(report.findings, key=lambda item: (item.row if item.row is not None else -1, item.field or "", item.rule, item.message)):
        row = "" if finding.row is None else str(finding.row)
        field = finding.field or ""
        message = finding.message.replace("|", "\\|").replace("\n", " ")
        lines.append(f"| {finding.rule} | {finding.severity} | {row} | {field} | {message} |")
    path.write_text("\n".join(lines) + "\n", encoding="utf-8")
    return path
