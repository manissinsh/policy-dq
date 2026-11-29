# policy-dq

A modular Python data-quality validator for CSV and JSON datasets. It loads YAML/JSON policies locally or retrieves a policy resource through a small stdio MCP flow, validates required fields and business rules, and produces console, JSON, and Markdown reports.

## Requirements

- Python 3.11+
- PyYAML
- pytest for tests

## Setup

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -e ".[dev]"
```

If `python` resolves to the Windows Store alias, use the Python executable from a virtual environment or an explicitly installed interpreter.

## CLI

These commands use Python directly, so they do not require the `policy-dq` executable to be on the Windows `PATH`. Run all commands from the project folder.

### Valid datasets

Validate the valid CSV dataset with the local YAML rules:

```powershell
python -m policy_dq.cli validate sample_data/valid.csv --rules sample_rules/customer-policy.yaml --output-dir output-valid-csv
```

Summarize the valid CSV report:

```powershell
python -m policy_dq.cli summarize output-valid-csv/report.json
```

Validate the valid JSON dataset with the local YAML rules:

```powershell
python -m policy_dq.cli validate sample_data/valid.json --rules sample_rules/customer-policy.yaml --output-dir output-valid-json
```

Summarize the valid JSON report:

```powershell
python -m policy_dq.cli summarize output-valid-json/report.json
```

### Invalid datasets

Validate the invalid CSV dataset with the local YAML rules:

```powershell
python -m policy_dq.cli validate sample_data/invalid.csv --rules sample_rules/customer-policy.yaml --output-dir output-invalid-csv
```

Summarize the invalid CSV report:

```powershell
python -m policy_dq.cli summarize output-invalid-csv/report.json
```

Validate the invalid JSON dataset with the local YAML rules:

```powershell
python -m policy_dq.cli validate sample_data/invalid.json --rules sample_rules/customer-policy.yaml --output-dir output-invalid-json
```

Summarize the invalid JSON report:

```powershell
python -m policy_dq.cli summarize output-invalid-json/report.json
```

Use the JSON rules file instead of YAML:

```powershell
python -m policy_dq.cli validate sample_data/invalid.csv --rules sample_rules/customer-policy.json --output-dir output-invalid-csv-json-rules
python -m policy_dq.cli summarize output-invalid-csv-json-rules/report.json
```

Invalid findings at or above `error` severity cause exit code `1`. Configuration/input errors return `2`.

### MCP-backed validation

Validate the valid CSV with MCP-provided rules:

```powershell
python -m policy_dq.cli validate sample_data/valid.csv --rules mcp://policy-dq/customer-standard --output-dir output-valid-mcp
python -m policy_dq.cli summarize output-valid-mcp/report.json
```

Validate the invalid CSV with MCP-provided rules:

```powershell
python -m policy_dq.cli validate sample_data/invalid.csv --rules mcp://policy-dq/customer-standard --output-dir output-invalid-mcp
python -m policy_dq.cli summarize output-invalid-mcp/report.json
```

### Severity threshold

Fail only at or above `critical` severity:

```powershell
python -m policy_dq.cli validate sample_data/invalid.csv --rules sample_rules/customer-policy.yaml --output-dir output-critical --threshold critical
python -m policy_dq.cli summarize output-critical/report.json
```

## Python API

```python
from policy_dq.api import validate_file

report = validate_file("sample_data/valid.csv", "sample_rules/customer-policy.yaml", "error")
print(report.passed, len(report.findings))
```

## MCP-backed rules

The project includes a local stdio MCP-style server that serves `customer-standard` rules. For complete MCP validation and summary commands, see the CLI section above.

The client starts `python -m policy_dq.mcp.server`, sends `initialize` and `resources/read`, and loads the returned JSON resource. Protocol setup requires no external MCP service. The resource source is also covered by integration tests.

## Rules

A YAML rules file is a top-level `rules` list:

```yaml
rules:
  - name: email_format
    type: regex
    field: email
    pattern: "[^@]+@[^@]+\\.[^@]+"
    severity: error
```

Supported types: `required`, `type`/`type_check`, `regex`, `numeric_range`, `uniqueness`, and `cross_field`. Numeric ranges use `min`/`max`; cross-field rules use `left`, `right`, and `operator`.

## Tests

```powershell
python -m pytest
```

## Assumptions and limitations

- JSON input is a list of objects; CSV values remain strings.
- ISO-style date strings can be compared lexicographically in cross-field fallback logic.
- Duplicate uniqueness findings are emitted once per duplicated value, not once per duplicate row.
- The included MCP server is local and simulated at the resource protocol level; it is designed for development and evaluation, not remote production deployment.
