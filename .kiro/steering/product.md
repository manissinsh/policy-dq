# Product

## Purpose
`policy-dq` provides repeatable, configurable data-quality validation for structured datasets.

## Target user
Developers and data engineers who need a small local validator in a pipeline or development workflow.

## Primary use case
A user points the CLI or Python API at CSV/JSON data and a YAML/JSON or MCP rule source, then receives a pass/fail result and reports.

## Success criteria
Both input formats work, all required rule types work, reports are deterministic, severity thresholds control exit behavior, and tests pass locally.
