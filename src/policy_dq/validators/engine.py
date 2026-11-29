import re
from collections import Counter
from collections.abc import Iterable
from typing import Any

from ..models import Finding, Severity


def _severity(rule: dict[str, Any]) -> Severity:
    value = str(rule.get("severity", "error")).lower()
    return value if value in {"info", "warning", "error", "critical"} else "error"


def _is_missing(value: Any) -> bool:
    return value is None or (isinstance(value, str) and not value.strip())


def _matches_type(value: Any, expected: str) -> bool:
    expected = expected.lower()
    if expected in {"integer", "int"}:
        try:
            int(str(value))
            return True
        except (TypeError, ValueError):
            return False
    if expected in {"number", "float", "numeric"}:
        try:
            float(str(value))
            return True
        except (TypeError, ValueError):
            return False
    if expected == "boolean":
        return str(value).lower() in {"true", "false", "1", "0", "yes", "no"}
    return isinstance(value, str)


def validate_rows(rows: Iterable[dict[str, Any]], rules: dict[str, Any]) -> list[Finding]:
    data = list(rows)
    findings: list[Finding] = []
    definitions = rules.get("rules", [])
    if not isinstance(definitions, list):
        raise TypeError("The 'rules' key must contain a list")

    for rule in definitions:
        if not isinstance(rule, dict):
            raise TypeError("Each rule must be an object")
        kind = str(rule.get("type", "")).lower().replace("-", "_")
        severity = _severity(rule)
        field = rule.get("field")
        name = str(rule.get("name", kind))

        if kind == "required":
            for index, row in enumerate(data, start=1):
                if _is_missing(row.get(field)):
                    findings.append(Finding(name, severity, index, str(field), f"Required field '{field}' is missing"))

        elif kind in {"type", "type_check"}:
            expected = str(rule.get("expected", rule.get("datatype", "string")))
            for index, row in enumerate(data, start=1):
                value = row.get(field)
                if not _is_missing(value) and not _matches_type(value, expected):
                    findings.append(Finding(name, severity, index, str(field), f"Field '{field}' must be of type {expected}"))

        elif kind in {"regex", "regex_check", "pattern"}:
            pattern = str(rule.get("pattern", ""))
            try:
                compiled = re.compile(pattern)
            except re.error as exc:
                raise ValueError(f"Invalid regex pattern in rule '{name}': {exc}") from exc
            for index, row in enumerate(data, start=1):
                value = row.get(field)
                if not _is_missing(value) and compiled.fullmatch(str(value)) is None:
                    findings.append(Finding(name, severity, index, str(field), f"Value does not match pattern {pattern}"))

        elif kind in {"numeric_range", "range", "numeric_min_max"}:
            minimum = rule.get("min")
            maximum = rule.get("max")
            for index, row in enumerate(data, start=1):
                value = row.get(field)
                if _is_missing(value):
                    continue
                try:
                    number = float(str(value))
                except (TypeError, ValueError):
                    continue
                if minimum is not None and number < float(minimum):
                    findings.append(Finding(name, severity, index, str(field), f"Value {number} is below minimum {minimum}"))
                if maximum is not None and number > float(maximum):
                    findings.append(Finding(name, severity, index, str(field), f"Value {number} is above maximum {maximum}"))

        elif kind == "uniqueness":
            values = [row.get(field) for row in data if not _is_missing(row.get(field))]
            counts = Counter(str(value) for value in values)
            seen: set[str] = set()
            for index, row in enumerate(data, start=1):
                value = row.get(field)
                if _is_missing(value):
                    continue
                text = str(value)
                if counts[text] > 1 and text not in seen:
                    seen.add(text)
                    findings.append(Finding(name, severity, None, str(field), f"Duplicate value '{text}' violates uniqueness"))

        elif kind in {"cross_field", "cross_field_validation"}:
            left = str(rule.get("left", rule.get("field_a", "")))
            right = str(rule.get("right", rule.get("field_b", "")))
            operator = str(rule.get("operator", ">=")).strip()
            for index, row in enumerate(data, start=1):
                left_value, right_value = row.get(left), row.get(right)
                if _is_missing(left_value) or _is_missing(right_value):
                    continue
                valid = False
                try:
                    if operator in {">=", "gte"}:
                        valid = float(str(left_value)) >= float(str(right_value))
                    elif operator in {"<=", "lte"}:
                        valid = float(str(left_value)) <= float(str(right_value))
                    elif operator == ">":
                        valid = float(str(left_value)) > float(str(right_value))
                    elif operator == "<":
                        valid = float(str(left_value)) < float(str(right_value))
                    elif operator in {"=", "=="}:
                        valid = str(left_value) == str(right_value)
                except (TypeError, ValueError):
                    valid = str(left_value) >= str(right_value)
                if not valid:
                    findings.append(Finding(name, severity, index, f"{left},{right}", f"Cross-field rule failed: {left} {operator} {right}"))
        else:
            raise ValueError(f"Unknown rule type '{kind}'")

    return findings
