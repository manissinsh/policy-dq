# Architecture Decisions

## Modular package layout

The project separates parsing, rule loading, validation, models, reporting, MCP transport, API orchestration, and CLI concerns. This keeps testable business logic outside command-line functions.

## Typed immutable findings

`Finding` is a frozen dataclass and `ValidationReport` is a typed model. This creates a clear API boundary and makes JSON/Markdown generation straightforward.

## Deterministic findings

The report and Markdown writer sort findings by row, field, rule, and message. The JSON report also serializes in a stable structure.

## Severity threshold

Each finding has one severity; an exit failure occurs only when a finding meets or exceeds the configured threshold. This allows warning-only or critical-only pipeline policies.

## MCP scope

A compact stdio JSON-RPC server demonstrates MCP initialization and resource retrieval without requiring a network or a larger framework. The official MCP SDK can be substituted later because rule loading already sits behind `load_mcp_rules`.

## CSV and JSON parsing

CSV is converted with `csv.DictReader`; JSON requires a top-level list of objects. This enforces predictable row-based validation while preserving simple stream behavior.

## Deferred scope

No remote HTTP transport, plugin discovery, database source, UI, or distributed rule cache is included. Those features would add complexity without improving the core assignment scope.
