# Design

## Architecture

- `parsers`: converts CSV/JSON files into row dictionaries.
- `rules`: normalizes local YAML/JSON or MCP-backed rules.
- `validators`: stateless validation engine and rule implementations.
- `models`: typed report and finding domain objects.
- `reporters`: JSON and Markdown rendering.
- `api.py`: orchestration for non-CLI users.
- `cli.py`: argument parsing and process exit behavior only.
- `mcp`: JSON-RPC-style stdio MCP server and subprocess client.

## Validation flow

Input file → parser → rules loader → validation engine → deterministic findings → threshold evaluation → report writers.

## MCP flow

The CLI recognizes `mcp://policy-dq/<resource>`, starts `policy_dq.mcp.server` as a stdio subprocess, performs initialize and resources/read requests, and parses the returned JSON resource. This keeps MCP protocol concerns outside validation logic and enables a real local demonstration.

## Report flow

The API creates a `ValidationReport`; JSON and Markdown writers receive only that model. Findings are sorted by row, field, rule, and message before serialization.

## Tradeoff

A small stdio JSON-RPC server is used instead of a full MCP SDK dependency. It demonstrates a real resource flow and is easy to evaluate locally; a production deployment may replace it with the official SDK and transport adapters.
