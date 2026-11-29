"""Small JSON-RPC MCP-style stdio resource server.

This is an intentionally compact MCP-compatible demonstration: it serves local
policy resources over initialize/resources/read requests, no network required.
"""
import json
import sys

RESOURCES = {
    "customer-standard": {
        "name": "Customer standard policy",
        "rules": [
            {"name": "customer_id_required", "type": "required", "field": "customer_id", "severity": "critical"},
            {"name": "email_format", "type": "regex", "field": "email", "pattern": r"[^@]+@[^@]+\\.[^@]+", "severity": "error"},
            {"name": "age_range", "type": "numeric_range", "field": "age", "min": 18, "max": 99, "severity": "error"},
        ],
    }
}


def respond(request_id: object, result: object) -> None:
    sys.stdout.write(json.dumps({"jsonrpc": "2.0", "id": request_id, "result": result}) + "\n")
    sys.stdout.flush()


def main() -> None:
    for line in sys.stdin:
        if not line.strip():
            continue
        request = json.loads(line)
        request_id = request.get("id")
        method = request.get("method")
        if method == "initialize":
            respond(request_id, {"protocolVersion": "2024-11-05", "serverInfo": {"name": "policy-dq-mcp", "version": "1"}, "capabilities": {"resources": {}}})
        elif method == "resources/list":
            respond(request_id, {"resources": [{"uri": f"mcp://policy-dq/{name}"} for name in sorted(RESOURCES)]})
        elif method == "resources/read":
            uri = str(request.get("params", {}).get("uri", ""))
            name = uri.rsplit("/", 1)[-1]
            if name not in RESOURCES:
                sys.stdout.write(json.dumps({"jsonrpc": "2.0", "id": request_id, "error": {"code": -32002, "message": "Resource not found"}}) + "\n")
                sys.stdout.flush()
            else:
                respond(request_id, {"contents": [{"uri": uri, "mimeType": "application/json", "text": json.dumps(RESOURCES[name])}]})
        else:
            sys.stdout.write(json.dumps({"jsonrpc": "2.0", "id": request_id, "error": {"code": -32601, "message": "Method not found"}}) + "\n")
            sys.stdout.flush()


if __name__ == "__main__":
    main()
