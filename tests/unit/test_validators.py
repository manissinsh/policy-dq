import pytest

from policy_dq.validators.engine import validate_rows


def findings_for(rule: dict, rows: list[dict]) -> list:
    return validate_rows(rows, {"rules": [rule]})


def test_required() -> None:
    assert len(findings_for({"name": "required", "type": "required", "field": "id"}, [{"id": ""}])) == 1


def test_type_check() -> None:
    assert len(findings_for({"name": "type", "type": "type", "field": "age", "expected": "integer"}, [{"age": "old"}])) == 1


def test_regex() -> None:
    assert len(findings_for({"name": "regex", "type": "regex", "field": "email", "pattern": r"[^@]+@[^@]+\\.[^@]+"}, [{"email": "bad"}])) == 1


def test_numeric_range() -> None:
    assert len(findings_for({"name": "range", "type": "numeric_range", "field": "age", "min": 18, "max": 99}, [{"age": "100"}])) == 1


def test_uniqueness() -> None:
    assert len(findings_for({"name": "unique", "type": "uniqueness", "field": "id"}, [{"id": "A"}, {"id": "A"}])) == 1


def test_cross_field() -> None:
    rows = [{"start": "2026-12-31", "end": "2026-01-01"}]
    rule = {"name": "dates", "type": "cross_field", "left": "end", "right": "start", "operator": ">="}
    assert len(findings_for(rule, rows)) == 1


def test_unknown_rule() -> None:
    with pytest.raises(ValueError, match="Unknown rule type"):
        validate_rows([], {"rules": [{"type": "mystery"}]})
