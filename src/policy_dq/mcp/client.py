import json
import os
import subprocess
import sys
from pathlib import Path
from typing import Any


def load_mcp_rules(source: str) -> dict[str, Any]:
    uri = source if source.startswith("mcp://") else f"mcp://{source}"
    project_root = Path(__file__).resolve().parents[3]
    env = os.environ.copy()
    env["PYTHONPATH"] = str(project_root / "src") + os.pathsep + env.get("PYTHONPATH", "")
    process = subprocess.Popen(
        [sys.executable, "-m", "policy_dq.mcp.server"],
        stdin=subprocess.PIPE,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        text=True,
        cwd=str(project_root),
        env=env,
    )
    assert process.stdin and process.stdout
    process.stdin.write(json.dumps({"jsonrpc": "2.0", "id": 1, "method": "initialize", "params": {}}) + "\n")
    process.stdin.write(json.dumps({"jsonrpc": "2.0", "id": 2, "method": "resources/read", "params": {"uri": uri}}) + "\n")
    process.stdin.flush()
    process.stdin.close()

    responses = []
    for line in process.stdout:
        responses.append(json.loads(line))
    process.wait(timeout=5)
    for response in responses:
        if response.get("id") == 2:
            if "error" in response:
                raise ValueError(response["error"]["message"])
            contents = response["result"]["contents"]
            if not contents:
                raise ValueError("MCP resource returned no content")
            return json.loads(contents[0]["text"])
    raise ValueError("MCP resource response was not received")
