# Kiro Usage

## Feature spec

Implementation followed a design-first feature spec in `.kiro/specs/policy-dq`:

- `requirements.md` defines the outcome and acceptance criteria.
- `design.md` records module boundaries, validation/report flows, MCP integration, and tradeoffs.
- `tasks.md` tracks the implementation work and completion status.

## Steering

- `product.md` fixes purpose, target user, use case, and success criteria.
- `tech.md` defines Python, package, test, lint, and typing choices.
- `structure.md` explains module boundaries and test layout.
- `quality.md` defines deterministic, maintainable implementation expectations.

## Hooks

- `tests-after-task.json` runs pytest after implementation tasks.
- `lint-after-edit.json` runs Ruff after Python source/test edits.
- `block-dangerous-commands.json` blocks destructive shell operations.

The test and lint hooks improve implementation quality by providing immediate feedback; the safety hook prevents accidental destructive commands.

## MCP integration

A local stdio MCP-style server serves `mcp://policy-dq/customer-standard`. The Python client initializes the server, reads a resource, and converts its JSON text into the normal rule dictionary used by the validation engine. Integration tests exercise this flow.

## Acceleration and corrections

The spec and steering files accelerated the initial module split and prevented validation or report logic from drifting into the CLI. The implementation was corrected to ensure finding ordering is deterministic, threshold behavior is driven by the severity rank, and MCP loading is isolated behind the rule loader. The compact MCP server was deliberately kept local and package-independent for reliable evaluation.
