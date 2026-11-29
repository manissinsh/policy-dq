import argparse
import json
import sys
from pathlib import Path

from .api import validate_file
from .reporters.json_report import write_json_report
from .reporters.markdown_report import write_markdown_report


def summarize(report_path: str | Path) -> int:
    path = Path(report_path)
    data = json.loads(path.read_text(encoding="utf-8"))
    print(f"Status: {data['passed']} | Rows: {data['row_count']} | Findings: {data['finding_count']}")
    for finding in data["findings"]:
        print(f"- [{finding['severity']}] {finding['rule']}: {finding['message']}")
    return 0


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="policy-dq")
    sub = parser.add_subparsers(dest="command", required=True)

    validate = sub.add_parser("validate", help="Validate an input dataset")
    validate.add_argument("input_file")
    validate.add_argument("--rules", required=True)
    validate.add_argument("--output-dir", default="output")
    validate.add_argument("--threshold", choices=["info", "warning", "error", "critical"], default="error")

    summarize_parser = sub.add_parser("summarize", help="Summarize a JSON report")
    summarize_parser.add_argument("report_json")
    return parser


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    if args.command == "summarize":
        return summarize(args.report_json)

    try:
        report = validate_file(args.input_file, args.rules, args.threshold)
        json_path = write_json_report(report, args.output_dir)
        write_markdown_report(report, args.output_dir)
        status = "PASS" if report.passed else "FAIL"
        print(f"Validation: {status}")
        print(f"Rows: {report.row_count} | Findings: {len(report.findings)}")
        print(f"Reports: {json_path}")
        return 0 if report.passed else 1
    except (OSError, ValueError, json.JSONDecodeError) as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
